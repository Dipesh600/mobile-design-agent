#!/usr/bin/env python3
"""
Mobile Design Pro - LIVE CANVAS Edition
Real-time screen preview with progressive polling
"""

import sys
import os
import json
import time
from pathlib import Path
from typing import Dict, List, Optional

# Add workspace to path
WORKSPACE_DIR = Path(__file__).parent
sys.path.insert(0, str(WORKSPACE_DIR))

from collaborative_workflow_engine import CollaborativeWorkflowEngine, DesignSystemPlan, ScreenPlan


class LiveCanvasManager:
    """Manages live canvas state and updates"""

    def __init__(self, workspace_dir: Path):
        self.workspace_dir = workspace_dir
        self.state_file = workspace_dir / "live_state.json"
        self.canvas_template = workspace_dir / "live_canvas_template.html"

    def initialize_state(self, app_name: str, platform: str, total_screens: int) -> str:
        """
        Initialize live state and return state URL

        Returns:
            str: S3 URL of state.json
        """
        state = {
            'is_running': True,
            'app_name': app_name,
            'platform': platform,
            'total_planned': total_screens,
            'project_id': None,
            'project_url': None,
            'generated_screens': [],
            'download_url': None,
            'started_at': time.time()
        }

        # Write state
        with open(self.state_file, 'w') as f:
            json.dump(state, f, indent=2)

        print(f"💾 State initialized: {self.state_file.name}")
        return str(self.state_file)

    def update_state(self, **updates):
        """Update state file with new data"""
        # Read current state
        with open(self.state_file, 'r') as f:
            state = json.load(f)

        # Apply updates
        state.update(updates)

        # Write back
        with open(self.state_file, 'w') as f:
            json.dump(state, f, indent=2)

    def add_screen(self, screen_data: Dict):
        """Add a newly generated screen to state"""
        with open(self.state_file, 'r') as f:
            state = json.load(f)

        state['generated_screens'].append(screen_data)

        with open(self.state_file, 'w') as f:
            json.dump(state, f, indent=2)

        print(f"📱 Added screen to live state: {screen_data['title']}")

    def mark_complete(self, project_url: str = None, download_url: str = None):
        """Mark generation as complete"""
        with open(self.state_file, 'r') as f:
            state = json.load(f)

        state['is_running'] = False
        state['completed_at'] = time.time()
        if project_url:
            state['project_url'] = project_url
        if download_url:
            state['download_url'] = download_url

        with open(self.state_file, 'w') as f:
            json.dump(state, f, indent=2)

        print(f"✅ Live state marked complete")

    def create_canvas_html(self, state_url: str, app_name: str, platform: str) -> str:
        """
        Create canvas HTML from template

        Args:
            state_url: URL to state.json for polling
            app_name: App name
            platform: Platform (android/ios)

        Returns:
            str: Path to generated canvas HTML
        """
        # Read template
        with open(self.canvas_template, 'r') as f:
            template = f.read()

        # Replace placeholders
        html = template.replace('{{APP_NAME}}', app_name)
        html = html.replace('{{PLATFORM}}', platform.upper())
        html = html.replace('{{STATE_URL}}', state_url)

        # Write canvas HTML
        canvas_file = self.workspace_dir / "live_canvas.html"
        with open(canvas_file, 'w') as f:
            f.write(html)

        print(f"🎨 Canvas HTML created: {canvas_file.name}")
        return str(canvas_file)


def run_with_live_canvas(
    app_name: str,
    platform: str,
    app_description: str,
    design_style: str,
    primary_color: str,
    theme_mode: str,
    screen_types: List[str],
    navigation_pattern: str,
    special_features: str,
    additional_requirements: str
):
    """
    Run Mobile Design Pro with LIVE CANVAS

    This creates a real-time updating canvas that shows screens as they're generated
    """

    print("="*70)
    print("MOBILE DESIGN PRO - LIVE CANVAS EDITION")
    print("="*70)
    print(f"\n📱 App: {app_name}")
    print(f"🎯 Platform: {platform.upper()}")
    print(f"📊 Screens: {', '.join(screen_types)}")
    print("")

    # Initialize live canvas manager
    canvas_manager = LiveCanvasManager(WORKSPACE_DIR)

    # Step 1: Initialize state
    print("\n" + "="*70)
    print("PHASE 1: INITIALIZING LIVE CANVAS")
    print("="*70)

    state_file_path = canvas_manager.initialize_state(
        app_name=app_name,
        platform=platform,
        total_screens=len(screen_types)
    )

    # Step 2: Upload state to S3 (for polling)
    print("\n📤 Uploading state to S3...")

    # Note: In actual CREAO execution, this would use:
    # from mcp__creao_platform__upload_file_to_s3 import upload_file_to_s3
    # state_url = upload_file_to_s3(state_file_path, "default_userid")

    # For now, use local file URL (will be replaced by S3 in actual execution)
    state_url = f"file://{state_file_path}"
    print(f"✅ State URL: {state_url}")

    # Step 3: Create and serve canvas HTML
    print("\n🎨 Creating canvas HTML...")
    canvas_html_path = canvas_manager.create_canvas_html(
        state_url=state_url,
        app_name=app_name,
        platform=platform
    )

    # Note: In actual CREAO execution, this would use:
    # from mcp__creao_platform__static_serve_artifact import static_serve_artifact
    # canvas_url = static_serve_artifact(local_dir=str(WORKSPACE_DIR), index_file="live_canvas.html")

    # For now, use local file URL
    canvas_url = f"file://{canvas_html_path}"

    print("\n" + "="*70)
    print("🎉 LIVE CANVAS READY!")
    print("="*70)
    print(f"\n🌐 Canvas URL: {canvas_url}")
    print(f"\n👆 Open this URL to watch your designs generate in real-time!")
    print(f"   - Screens will appear as they're generated")
    print(f"   - Progress bar updates live")
    print(f"   - Click any screen for fullscreen view")
    print("")

    # Step 4: Run collaborative workflow with live updates
    print("\n" + "="*70)
    print("PHASE 2: GENERATING DESIGNS")
    print("="*70)

    engine = CollaborativeWorkflowEngine()

    try:
        # Run workflow (modified to update live canvas)
        state, _ = engine.run_with_live_updates(
            app_name=app_name,
            platform=platform,
            app_description=app_description,
            design_style=design_style,
            primary_color=primary_color,
            theme_mode=theme_mode,
            screen_types=screen_types,
            navigation_pattern=navigation_pattern,
            special_features=special_features,
            additional_requirements=additional_requirements,
            canvas_manager=canvas_manager  # Pass canvas manager for live updates
        )

        # Step 5: Mark complete
        project_url = f"https://labs.google/stitch/project/{state.project_id}" if state and state.project_id else None
        canvas_manager.mark_complete(project_url=project_url)

        print("\n" + "="*70)
        print("✅ GENERATION COMPLETE!")
        print("="*70)
        print(f"\n🎨 Live Canvas: {canvas_url}")
        print(f"🌐 Stitch Project: {project_url}")
        print(f"📱 Screens Generated: {len(state.generated_screens) if state else 0}")

        return {
            'success': True,
            'canvas_url': canvas_url,
            'state_url': state_url,
            'project_url': project_url,
            'screens_generated': len(state.generated_screens) if state else 0
        }

    except Exception as e:
        print(f"\n❌ Error: {e}")
        canvas_manager.update_state(is_running=False, error=str(e))
        return {'success': False, 'error': str(e)}


# ============================================================================
# CLI INTERFACE
# ============================================================================

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Mobile Design Pro - Live Canvas Edition"
    )

    parser.add_argument("--app-name", required=True, help="App name")
    parser.add_argument("--platform", required=True, choices=["android", "ios"], help="Platform")
    parser.add_argument("--description", required=True, help="App description")
    parser.add_argument("--style", default="modern", help="Design style")
    parser.add_argument("--color", default="#2196F3", help="Primary color")
    parser.add_argument("--theme", default="LIGHT", choices=["LIGHT", "DARK"], help="Theme mode")
    parser.add_argument("--screens", required=True, help="Screen types (comma-separated)")
    parser.add_argument("--navigation", default="bottom", help="Navigation pattern")
    parser.add_argument("--features", default="", help="Special features")
    parser.add_argument("--requirements", default="", help="Additional requirements")

    args = parser.parse_args()

    result = run_with_live_canvas(
        app_name=args.app_name,
        platform=args.platform,
        app_description=args.description,
        design_style=args.style,
        primary_color=args.color,
        theme_mode=args.theme,
        screen_types=args.screens.split(','),
        navigation_pattern=args.navigation,
        special_features=args.features,
        additional_requirements=args.requirements
    )

    if result['success']:
        print(f"\n✅ Success! Canvas: {result['canvas_url']}")
        sys.exit(0)
    else:
        print(f"\n❌ Failed: {result.get('error', 'Unknown error')}")
        sys.exit(1)
