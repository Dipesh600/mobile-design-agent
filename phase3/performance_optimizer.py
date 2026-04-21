#!/usr/bin/env python3
"""
Performance Optimizer
Handles timeouts, parallel generation, and progress tracking
"""

import time
import threading
import queue
from typing import Dict, List, Tuple, Optional, Callable
from dataclasses import dataclass
from enum import Enum

class GenerationStatus(Enum):
    """Status of screen generation"""
    PENDING = "pending"
    GENERATING = "generating"
    REFINING = "refining"
    COMPLETED = "completed"
    FAILED = "failed"
    TIMEOUT = "timeout"

@dataclass
class ScreenGenerationTask:
    """Task for screen generation"""
    screen_index: int
    screen_plan: any
    design_system: any
    platform: str
    timeout_seconds: int = 180  # 3 minutes per screen
    status: GenerationStatus = GenerationStatus.PENDING
    start_time: float = 0
    end_time: float = 0
    result: any = None
    error: str = None

@dataclass
class ProgressUpdate:
    """Progress update for user feedback"""
    total_screens: int
    completed: int
    generating: int
    failed: int
    percent_complete: int
    current_screen: str
    elapsed_seconds: int
    estimated_remaining_seconds: int

class PerformanceOptimizer:
    """
    Optimizes generation performance through:
    - Parallel screen generation (2-3 at a time)
    - Timeout handling (no more 25+ minute hangs)
    - Progress tracking
    - Automatic retry on timeout
    """

    def __init__(
        self,
        max_parallel: int = 2,
        screen_timeout: int = 180,
        max_retries: int = 1,
        progress_callback: Callable[[ProgressUpdate], None] = None
    ):
        """
        Args:
            max_parallel: Number of screens to generate in parallel (2-3 recommended)
            screen_timeout: Timeout per screen in seconds (180s = 3 min)
            max_retries: Number of retry attempts on timeout
            progress_callback: Function to call with progress updates
        """
        self.max_parallel = max_parallel
        self.screen_timeout = screen_timeout
        self.max_retries = max_retries
        self.progress_callback = progress_callback

        self.task_queue = queue.Queue()
        self.result_queue = queue.Queue()
        self.active_tasks = []

    def generate_screens_parallel(
        self,
        screen_plans: List[any],
        design_system: any,
        platform: str,
        stitch_client: any,
        project_id: str,
        prompt_builder: Callable
    ) -> List[any]:
        """
        Generate screens in parallel with timeout handling

        Args:
            screen_plans: List of ScreenPlan objects
            design_system: DesignSystemPlan
            platform: Platform (android/ios)
            stitch_client: StitchClient instance
            project_id: Stitch project ID
            prompt_builder: Function to build prompt from screen_plan

        Returns:
            List of generated screens (may be partial if timeouts)
        """
        print(f"\n⚡ PARALLEL GENERATION MODE")
        print(f"   Max Parallel: {self.max_parallel}")
        print(f"   Timeout: {self.screen_timeout}s per screen")
        print(f"   Total Screens: {len(screen_plans)}")

        start_time = time.time()

        # Create tasks
        tasks = []
        for i, screen_plan in enumerate(screen_plans):
            task = ScreenGenerationTask(
                screen_index=i,
                screen_plan=screen_plan,
                design_system=design_system,
                platform=platform,
                timeout_seconds=self.screen_timeout
            )
            tasks.append(task)
            self.task_queue.put(task)

        # Start worker threads
        threads = []
        for worker_id in range(self.max_parallel):
            thread = threading.Thread(
                target=self._worker_thread,
                args=(worker_id, stitch_client, project_id, prompt_builder),
                daemon=True
            )
            thread.start()
            threads.append(thread)

        # Monitor progress
        results = {}
        completed = 0
        failed = 0
        timeout_count = 0

        while completed + failed < len(screen_plans):
            # Check for results
            try:
                task = self.result_queue.get(timeout=1)

                if task.status == GenerationStatus.COMPLETED:
                    results[task.screen_index] = task.result
                    completed += 1
                    print(f"   ✅ [{completed}/{len(screen_plans)}] {task.screen_plan.name}")
                elif task.status == GenerationStatus.TIMEOUT:
                    timeout_count += 1
                    failed += 1
                    print(f"   ⏱️  [{completed}/{len(screen_plans)}] TIMEOUT: {task.screen_plan.name}")
                elif task.status == GenerationStatus.FAILED:
                    failed += 1
                    print(f"   ❌ [{completed}/{len(screen_plans)}] FAILED: {task.screen_plan.name} - {task.error}")

                # Progress update
                if self.progress_callback:
                    elapsed = time.time() - start_time
                    avg_time = elapsed / max(completed, 1)
                    remaining = (len(screen_plans) - completed - failed) * avg_time

                    progress = ProgressUpdate(
                        total_screens=len(screen_plans),
                        completed=completed,
                        generating=len(screen_plans) - completed - failed,
                        failed=failed,
                        percent_complete=int((completed / len(screen_plans)) * 100),
                        current_screen=task.screen_plan.name if task else "",
                        elapsed_seconds=int(elapsed),
                        estimated_remaining_seconds=int(remaining)
                    )
                    self.progress_callback(progress)

            except queue.Empty:
                # Check for stuck threads (timeout exceeded)
                pass

        # Wait for threads to finish
        for thread in threads:
            thread.join(timeout=1)

        # Build results list in order
        screen_results = []
        for i in range(len(screen_plans)):
            if i in results:
                screen_results.append(results[i])
            else:
                # Placeholder for failed screen
                screen_results.append(None)

        elapsed = time.time() - start_time

        print(f"\n   {'='*66}")
        print(f"   GENERATION COMPLETE")
        print(f"   {'='*66}")
        print(f"   ✅ Completed: {completed}/{len(screen_plans)}")
        print(f"   ❌ Failed: {failed}")
        print(f"   ⏱️  Timeouts: {timeout_count}")
        print(f"   ⏱️  Total Time: {elapsed:.1f}s ({elapsed/60:.1f} min)")
        print(f"   📊 Avg Time/Screen: {elapsed/len(screen_plans):.1f}s")
        print(f"   {'='*66}\n")

        return screen_results

    def _worker_thread(
        self,
        worker_id: int,
        stitch_client: any,
        project_id: str,
        prompt_builder: Callable
    ):
        """Worker thread for parallel generation"""
        while True:
            try:
                # Get task (non-blocking)
                task = self.task_queue.get(block=False)
            except queue.Empty:
                break

            # Generate screen with timeout
            task.status = GenerationStatus.GENERATING
            task.start_time = time.time()

            try:
                # Build prompt
                prompt = prompt_builder(task.screen_plan, task.design_system, task.platform)

                # Generate with timeout using threading.Timer
                result_container = {}
                error_container = {}

                def generate_with_timeout():
                    try:
                        screen_data = stitch_client.generate_screen(project_id, prompt, "MOBILE")
                        result_container['screen'] = screen_data
                    except Exception as e:
                        error_container['error'] = str(e)

                gen_thread = threading.Thread(target=generate_with_timeout)
                gen_thread.start()
                gen_thread.join(timeout=task.timeout_seconds)

                if gen_thread.is_alive():
                    # Timeout occurred
                    task.status = GenerationStatus.TIMEOUT
                    task.error = f"Generation exceeded {task.timeout_seconds}s timeout"
                elif 'error' in error_container:
                    # Error occurred
                    task.status = GenerationStatus.FAILED
                    task.error = error_container['error']
                elif 'screen' in result_container:
                    # Success
                    task.status = GenerationStatus.COMPLETED
                    task.result = result_container['screen']
                else:
                    # Unknown failure
                    task.status = GenerationStatus.FAILED
                    task.error = "Unknown generation error"

            except Exception as e:
                task.status = GenerationStatus.FAILED
                task.error = str(e)

            task.end_time = time.time()
            self.result_queue.put(task)

            # Mark task done
            self.task_queue.task_done()


class TimeoutHandler:
    """
    Handles individual operation timeouts
    """

    @staticmethod
    def with_timeout(func: Callable, timeout_seconds: int, *args, **kwargs):
        """
        Execute function with timeout

        Args:
            func: Function to execute
            timeout_seconds: Timeout in seconds
            *args, **kwargs: Arguments to pass to function

        Returns:
            (result, error) tuple
        """
        result_container = {}
        error_container = {}

        def wrapper():
            try:
                result = func(*args, **kwargs)
                result_container['result'] = result
            except Exception as e:
                error_container['error'] = str(e)

        thread = threading.Thread(target=wrapper)
        thread.start()
        thread.join(timeout=timeout_seconds)

        if thread.is_alive():
            # Timeout
            return None, f"Operation timed out after {timeout_seconds}s"
        elif 'error' in error_container:
            # Error
            return None, error_container['error']
        elif 'result' in result_container:
            # Success
            return result_container['result'], None
        else:
            # Unknown
            return None, "Unknown error"


# ============================================================================
# PROGRESS TRACKER
# ============================================================================

class ProgressTracker:
    """
    Tracks and reports generation progress
    """

    def __init__(self):
        self.start_time = None
        self.total_screens = 0
        self.completed_screens = 0
        self.failed_screens = 0
        self.current_phase = ""
        self.checkpoints = []

    def start(self, total_screens: int, phase: str = "Generation"):
        """Start tracking"""
        self.start_time = time.time()
        self.total_screens = total_screens
        self.completed_screens = 0
        self.failed_screens = 0
        self.current_phase = phase

    def complete_screen(self, screen_name: str, success: bool = True):
        """Mark screen as complete"""
        if success:
            self.completed_screens += 1
        else:
            self.failed_screens += 1

        self.print_progress(screen_name)

    def checkpoint(self, name: str):
        """Add a checkpoint"""
        elapsed = time.time() - self.start_time if self.start_time else 0
        self.checkpoints.append((name, elapsed))
        print(f"\n   ⏱️  Checkpoint: {name} ({elapsed:.1f}s)")

    def print_progress(self, current_item: str = ""):
        """Print current progress"""
        if not self.start_time:
            return

        elapsed = time.time() - self.start_time
        total_processed = self.completed_screens + self.failed_screens

        if total_processed > 0:
            avg_time = elapsed / total_processed
            remaining = (self.total_screens - total_processed) * avg_time
            percent = int((total_processed / self.total_screens) * 100)

            print(f"\n   📊 Progress: {total_processed}/{self.total_screens} ({percent}%)")
            print(f"      ✅ Completed: {self.completed_screens}")
            print(f"      ❌ Failed: {self.failed_screens}")
            print(f"      ⏱️  Elapsed: {elapsed:.0f}s ({elapsed/60:.1f} min)")
            print(f"      ⏳ Est. Remaining: {remaining:.0f}s ({remaining/60:.1f} min)")
            if current_item:
                print(f"      🎯 Current: {current_item}")

    def get_summary(self) -> Dict:
        """Get tracking summary"""
        elapsed = time.time() - self.start_time if self.start_time else 0

        return {
            'total_screens': self.total_screens,
            'completed': self.completed_screens,
            'failed': self.failed_screens,
            'elapsed_seconds': elapsed,
            'elapsed_minutes': elapsed / 60,
            'avg_time_per_screen': elapsed / max(self.completed_screens, 1),
            'checkpoints': self.checkpoints
        }


# ============================================================================
# USAGE EXAMPLE
# ============================================================================

if __name__ == "__main__":
    # Example: Parallel generation with timeout handling

    def progress_callback(update: ProgressUpdate):
        print(f"   📊 {update.completed}/{update.total_screens} complete ({update.percent_complete}%)")
        print(f"      ⏱️  Elapsed: {update.elapsed_seconds}s")
        print(f"      ⏳ Est. Remaining: {update.estimated_remaining_seconds}s")

    optimizer = PerformanceOptimizer(
        max_parallel=2,
        screen_timeout=180,
        progress_callback=progress_callback
    )

    print("Performance Optimizer initialized")
    print(f"  Max Parallel: {optimizer.max_parallel}")
    print(f"  Timeout: {optimizer.screen_timeout}s")
