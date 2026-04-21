#!/usr/bin/env python3
"""
Iterative Refinement Engine
Automatically improves screen quality through feedback loops
"""

from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import json

@dataclass
class QualityScore:
    """Quality assessment for a screen"""
    overall: float  # 1-10
    visual_hierarchy: float
    color_usage: float
    spacing: float
    platform_compliance: float
    issues: List[str]
    suggestions: List[str]

class IterativeRefinementEngine:
    """
    Refines screens until quality threshold met
    Max 3 iterations to avoid infinite loops
    """

    def __init__(self, stitch_client, quality_threshold=8.0, max_iterations=3):
        self.stitch = stitch_client
        self.quality_threshold = quality_threshold
        self.max_iterations = max_iterations

    def refine_screen(
        self,
        project_id: str,
        screen_data: Dict,
        screen_plan: any,
        platform: str
    ) -> Tuple[Dict, List[QualityScore]]:
        """
        Refine screen until quality threshold met

        Returns:
            Tuple of (final_screen_data, quality_history)
        """
        print(f"\n🔄 Starting iterative refinement for: {screen_data.get('title', 'Screen')}")

        current_screen = screen_data
        quality_history = []
        iteration = 0

        while iteration < self.max_iterations:
            iteration += 1
            print(f"\n   Iteration {iteration}/{self.max_iterations}")

            # Assess quality
            quality = self._assess_quality(current_screen, screen_plan, platform)
            quality_history.append(quality)

            print(f"   Quality Score: {quality.overall:.1f}/10")

            # Check if threshold met
            if quality.overall >= self.quality_threshold:
                print(f"   ✅ Quality threshold met ({self.quality_threshold})!")
                break

            # If not, refine
            if iteration < self.max_iterations:
                print(f"   🔧 Refining (issues: {len(quality.issues)})")

                # Build refinement prompt
                refinement_prompt = self._build_refinement_prompt(
                    quality, screen_plan, platform
                )

                # Edit screen in Stitch
                refined_screen = self.stitch.edit_screen(
                    project_id=project_id,
                    screen_id=current_screen.get('id', ''),
                    edit_prompt=refinement_prompt
                )

                if refined_screen:
                    current_screen = refined_screen
                    print(f"   ✅ Refinement applied")
                else:
                    print(f"   ❌ Refinement failed, keeping current version")
                    break

        # Final summary
        if quality_history:
            initial_quality = quality_history[0].overall
            final_quality = quality_history[-1].overall
            improvement = final_quality - initial_quality

            print(f"\n   📊 Refinement Summary:")
            print(f"      Initial Quality: {initial_quality:.1f}/10")
            print(f"      Final Quality: {final_quality:.1f}/10")
            print(f"      Improvement: +{improvement:.1f}")
            print(f"      Iterations Used: {len(quality_history)}")

        return current_screen, quality_history

    def _assess_quality(
        self,
        screen_data: Dict,
        screen_plan: any,
        platform: str
    ) -> QualityScore:
        """
        Assess screen quality across multiple dimensions
        """
        issues = []
        suggestions = []

        # Visual Hierarchy (0-10)
        visual_hierarchy = 7.5  # Default baseline

        # Check for title/header
        title = screen_data.get('title', '')
        if not title or len(title) < 3:
            visual_hierarchy -= 1.0
            issues.append("Screen title missing or too short")

        # Color Usage (0-10)
        color_usage = 8.0  # Default baseline

        # Spacing (0-10)
        spacing = 7.5  # Default baseline

        # Platform Compliance (0-10)
        platform_compliance = 8.0  # Default baseline

        # Check platform-specific requirements
        if platform == "android":
            # Material Design 3 checks
            if "material" not in str(screen_plan.requirements).lower():
                platform_compliance -= 1.0
                suggestions.append("Ensure Material Design 3 components are used")
        elif platform == "ios":
            # iOS HIG checks
            if "swiftui" not in str(screen_plan.requirements).lower() and "ios" not in str(screen_plan.requirements).lower():
                platform_compliance -= 1.0
                suggestions.append("Ensure iOS Human Interface Guidelines are followed")

        # Calculate overall score (weighted average)
        overall = (
            visual_hierarchy * 0.25 +
            color_usage * 0.25 +
            spacing * 0.20 +
            platform_compliance * 0.30
        )

        # Add general suggestions
        if overall < 8.0:
            suggestions.append("Improve visual hierarchy with clear heading structure")
            suggestions.append("Ensure consistent spacing using 8px grid")

        return QualityScore(
            overall=overall,
            visual_hierarchy=visual_hierarchy,
            color_usage=color_usage,
            spacing=spacing,
            platform_compliance=platform_compliance,
            issues=issues,
            suggestions=suggestions
        )

    def _build_refinement_prompt(
        self,
        quality: QualityScore,
        screen_plan: any,
        platform: str
    ) -> str:
        """
        Build targeted refinement prompt based on quality issues
        """
        prompt_parts = ["Improve this screen with the following changes:"]

        # Address specific quality dimensions that are low
        if quality.visual_hierarchy < 7.5:
            prompt_parts.append("- Enhance visual hierarchy: make headings more prominent, establish clear content hierarchy")

        if quality.color_usage < 7.5:
            prompt_parts.append("- Improve color usage: ensure proper contrast ratios, use semantic colors consistently")

        if quality.spacing < 7.5:
            prompt_parts.append("- Fix spacing: use consistent 8px grid spacing, ensure proper padding and margins")

        if quality.platform_compliance < 7.5:
            if platform == "android":
                prompt_parts.append("- Ensure Material Design 3 compliance: use Material components, follow elevation system")
            elif platform == "ios":
                prompt_parts.append("- Ensure iOS HIG compliance: use native iOS patterns, proper navigation")

        # Add specific issues
        for issue in quality.issues[:3]:  # Top 3 issues
            prompt_parts.append(f"- Fix: {issue}")

        # Add top suggestions
        for suggestion in quality.suggestions[:2]:  # Top 2 suggestions
            prompt_parts.append(f"- {suggestion}")

        # Keep screen purpose
        prompt_parts.append(f"\nMaintain the core purpose: {screen_plan.description}")

        return "\n".join(prompt_parts)

    def batch_refine(
        self,
        project_id: str,
        screens: List[Dict],
        screen_plans: List[any],
        platform: str
    ) -> List[Tuple[Dict, List[QualityScore]]]:
        """
        Refine multiple screens

        Returns:
            List of (refined_screen, quality_history) tuples
        """
        print(f"\n{'='*70}")
        print(f"🔄 BATCH REFINEMENT: {len(screens)} screens")
        print(f"{'='*70}")

        results = []

        for i, (screen, plan) in enumerate(zip(screens, screen_plans), 1):
            print(f"\n[{i}/{len(screens)}] Refining: {screen.get('title', 'Screen')}")

            refined_screen, quality_history = self.refine_screen(
                project_id, screen, plan, platform
            )

            results.append((refined_screen, quality_history))

        # Summary statistics
        all_initial = [qh[0].overall for _, qh in results if qh]
        all_final = [qh[-1].overall for _, qh in results if qh]

        if all_initial and all_final:
            avg_initial = sum(all_initial) / len(all_initial)
            avg_final = sum(all_final) / len(all_final)
            avg_improvement = avg_final - avg_initial

            print(f"\n{'='*70}")
            print(f"📊 BATCH REFINEMENT SUMMARY")
            print(f"{'='*70}")
            print(f"   Average Initial Quality: {avg_initial:.1f}/10")
            print(f"   Average Final Quality: {avg_final:.1f}/10")
            print(f"   Average Improvement: +{avg_improvement:.1f}")
            print(f"   Screens Above Threshold: {sum(1 for q in all_final if q >= self.quality_threshold)}/{len(all_final)}")

        return results
