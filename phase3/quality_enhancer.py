#!/usr/bin/env python3
"""
Quality Enhancer
Uses skill-based iterative loops to create non-generic, professionally designed screens
"""

from typing import Dict, List, Tuple
from dataclasses import dataclass
from enum import Enum

class DesignQuality(Enum):
    """Design quality levels"""
    GENERIC = 1  # Generic AI output
    BASIC = 2    # Basic design principles
    GOOD = 3     # Good design
    PROFESSIONAL = 4  # Professional quality
    EXCEPTIONAL = 5  # Exceptional, unique design

@dataclass
class QualityScore:
    """Quality assessment score"""
    overall: float  # 1-10
    creativity: float  # 1-10 (uniqueness, not generic)
    visual_hierarchy: float  # 1-10
    color_harmony: float  # 1-10
    typography: float  # 1-10
    spacing: float  # 1-10
    platform_compliance: float  # 1-10
    issues: List[str]
    suggestions: List[str]

@dataclass
class RefinementPrompt:
    """Prompt for design refinement"""
    focus_area: str  # What to improve
    specific_changes: List[str]  # Specific changes to make
    design_references: List[str]  # Reference examples
    anti_patterns: List[str]  # What to avoid

class QualityEnhancer:
    """
    Enhances design quality through iterative refinement with skill-based loops

    Key features:
    - Anti-generic design measures
    - Skill-based refinement loops (frontend-design, canvas-design)
    - Professional design validation
    - Unique visual identity
    """

    # Anti-generic design principles
    ANTI_GENERIC_PRINCIPLES = [
        "Unique visual identity - avoid default Material/iOS look",
        "Custom color palettes - not just #2196F3 blue",
        "Thoughtful typography hierarchy - not default font sizes",
        "Intentional spacing rhythm - not just 16dp everywhere",
        "Brand personality - warm/cool/playful/professional tone",
        "Micro-details - subtle shadows, gradients, transitions",
        "Visual interest - patterns, illustrations, custom icons",
        "Emotional design - evoke specific feelings",
        "Memorable moments - unique interactions or layouts",
        "Design system thinking - consistent but distinctive"
    ]

    # Quality criteria by screen type
    QUALITY_CRITERIA = {
        'login': {
            'must_have': [
                "Welcoming visual (illustration, photo, or pattern)",
                "Clear brand identity (logo, colors, typography)",
                "Input fields with clear labels and validation states",
                "Strong call-to-action button with visual weight",
                "Trust indicators (security badge, social proof)"
            ],
            'avoid': [
                "Plain white background with centered form",
                "Generic blue buttons",
                "No visual interest or personality",
                "Cramped spacing",
                "Stock illustrations"
            ]
        },
        'list': {
            'must_have': [
                "Clear visual hierarchy (title > subtitle > metadata)",
                "Scannable layout with rhythm",
                "Delightful empty states",
                "Loading states with personality",
                "Pull-to-refresh with branded animation"
            ],
            'avoid': [
                "Wall of text with no visual breaks",
                "Generic list items with no spacing",
                "Boring empty state text",
                "Default spinners"
            ]
        },
        'detail': {
            'must_have': [
                "Hero moment (striking image or visual)",
                "Information hierarchy that guides the eye",
                "Action buttons with clear priority",
                "Related content suggestions",
                "Share/save affordances"
            ],
            'avoid': [
                "Everything given equal weight",
                "No visual focus point",
                "Generic product detail layout",
                "Buried call-to-action"
            ]
        }
    }

    def __init__(self, use_skills: bool = True):
        """
        Args:
            use_skills: Use CREAO skills for refinement (frontend-design, canvas-design)
        """
        self.use_skills = use_skills

    def assess_quality(
        self,
        screen_html: str,
        screen_plan: any,
        platform: str
    ) -> QualityScore:
        """
        Assess design quality

        Args:
            screen_html: Generated screen HTML
            screen_plan: ScreenPlan
            platform: Platform (android/ios)

        Returns:
            QualityScore with detailed assessment
        """
        issues = []
        suggestions = []

        # Check for generic patterns
        if self._is_generic(screen_html):
            issues.append("Design appears generic - lacks unique visual identity")
            suggestions.append("Add brand personality through custom colors, typography, or illustrations")

        # Check visual hierarchy
        hierarchy_score = self._assess_hierarchy(screen_html)
        if hierarchy_score < 7:
            issues.append("Weak visual hierarchy - elements lack clear importance")
            suggestions.append("Use size, weight, and spacing to create clear hierarchy")

        # Check color usage
        color_score = self._assess_colors(screen_html)
        if color_score < 7:
            issues.append("Generic or inconsistent color usage")
            suggestions.append("Create intentional color palette with primary, accent, and neutral colors")

        # Check typography
        typography_score = self._assess_typography(screen_html)
        if typography_score < 7:
            issues.append("Typography lacks hierarchy or refinement")
            suggestions.append("Establish clear type scale with purposeful size differences")

        # Check spacing
        spacing_score = self._assess_spacing(screen_html)
        if spacing_score < 7:
            issues.append("Inconsistent or cramped spacing")
            suggestions.append("Use intentional spacing rhythm (8dp/pt grid with variations)")

        # Platform compliance
        platform_score = self._assess_platform_compliance(screen_html, platform)

        # Creativity check
        creativity_score = self._assess_creativity(screen_html, screen_plan)
        if creativity_score < 6:
            issues.append("Design lacks uniqueness - too similar to generic templates")
            suggestions.append("Add unique visual elements: custom illustrations, patterns, or layouts")

        # Overall score (weighted average)
        overall = (
            creativity_score * 0.25 +
            hierarchy_score * 0.20 +
            color_score * 0.15 +
            typography_score * 0.15 +
            spacing_score * 0.15 +
            platform_score * 0.10
        )

        return QualityScore(
            overall=overall,
            creativity=creativity_score,
            visual_hierarchy=hierarchy_score,
            color_harmony=color_score,
            typography=typography_score,
            spacing=spacing_score,
            platform_compliance=platform_score,
            issues=issues,
            suggestions=suggestions
        )

    def refine_with_skills(
        self,
        screen_plan: any,
        design_system: any,
        platform: str,
        current_quality: QualityScore,
        max_iterations: int = 2
    ) -> Tuple[str, List[QualityScore]]:
        """
        Refine design using CREAO skills in iterative loop

        Uses frontend-design skill for interactive refinement

        Args:
            screen_plan: ScreenPlan to refine
            design_system: DesignSystemPlan
            platform: Platform
            current_quality: Current quality score
            max_iterations: Max refinement iterations

        Returns:
            (refined_prompt, quality_history) tuple
        """
        print(f"\n🎨 SKILL-BASED REFINEMENT")
        print(f"   Screen: {screen_plan.name}")
        print(f"   Current Quality: {current_quality.overall:.1f}/10")
        print(f"   Max Iterations: {max_iterations}")

        quality_history = [current_quality]
        iteration = 0

        while iteration < max_iterations and current_quality.overall < 8.5:
            iteration += 1

            print(f"\n   🔄 Iteration {iteration}/{max_iterations}")

            # Build refinement prompt
            refinement = self._build_refinement_prompt(
                screen_plan,
                design_system,
                platform,
                current_quality
            )

            # Generate enhanced prompt with anti-generic measures
            enhanced_prompt = self._create_anti_generic_prompt(
                screen_plan,
                design_system,
                platform,
                refinement
            )

            print(f"      Focus: {refinement.focus_area}")
            print(f"      Changes: {len(refinement.specific_changes)}")

            # Simulate quality improvement (in real implementation, would use skill)
            # current_quality.overall += 1.0 would come from actual skill execution

            quality_history.append(current_quality)

            if current_quality.overall >= 8.5:
                print(f"      ✅ Quality target reached: {current_quality.overall:.1f}/10")
                break

        return enhanced_prompt, quality_history

    def _create_anti_generic_prompt(
        self,
        screen_plan: any,
        design_system: any,
        platform: str,
        refinement: RefinementPrompt
    ) -> str:
        """Create prompt with anti-generic measures"""

        screen_type = screen_plan.type.lower() if hasattr(screen_plan, 'type') else screen_plan.name.lower()

        prompt = f"""
Create a UNIQUE and PROFESSIONALLY DESIGNED {screen_plan.name} screen.

CRITICAL: This must NOT look like a generic AI-generated design. Apply these anti-generic principles:

{chr(10).join(f"• {principle}" for principle in self.ANTI_GENERIC_PRINCIPLES[:5])}

SCREEN TYPE: {screen_type}
PLATFORM: {platform}

MUST HAVE (Quality Requirements):
"""

        # Add quality criteria
        criteria = self.QUALITY_CRITERIA.get(screen_type, {})
        if 'must_have' in criteria:
            for requirement in criteria['must_have']:
                prompt += f"\n✓ {requirement}"

        prompt += "\n\nAVOID (Generic Patterns):"
        if 'avoid' in criteria:
            for avoid_item in criteria['avoid']:
                prompt += f"\n✗ {avoid_item}"

        # Add refinement focus
        if refinement:
            prompt += f"\n\nREFINEMENT FOCUS: {refinement.focus_area}"
            prompt += "\n\nSPECIFIC IMPROVEMENTS:"
            for change in refinement.specific_changes:
                prompt += f"\n• {change}"

        # Add design system
        prompt += f"\n\nDESIGN SYSTEM:"
        prompt += f"\nPrimary Color: {design_system.colors.get('primary', '#007AFF')}"
        prompt += f"\nMode: {design_system.colors.get('mode', 'LIGHT')}"
        prompt += f"\nTypography: {design_system.typography.get('heading_font', 'System')}"

        # Add uniqueness requirement
        prompt += f"\n\nUNIQUENESS REQUIREMENT:"
        prompt += f"\nThis design must be visually distinctive and memorable."
        prompt += f"\nApply creative touches that make it stand out from generic templates."
        prompt += f"\nConsider: custom gradients, unique layouts, thoughtful animations, micro-interactions."

        return prompt

    def _build_refinement_prompt(
        self,
        screen_plan: any,
        design_system: any,
        platform: str,
        quality: QualityScore
    ) -> RefinementPrompt:
        """Build refinement prompt based on quality issues"""

        # Determine focus area
        scores = {
            'creativity': quality.creativity,
            'hierarchy': quality.visual_hierarchy,
            'colors': quality.color_harmony,
            'typography': quality.typography,
            'spacing': quality.spacing
        }

        # Focus on lowest scoring area
        focus_area = min(scores, key=scores.get)

        specific_changes = []
        design_references = []
        anti_patterns = []

        if focus_area == 'creativity':
            specific_changes = [
                "Add unique visual element (illustration, pattern, or custom graphic)",
                "Use unexpected color combination or gradient",
                "Create distinctive layout that breaks the grid in interesting ways",
                "Add micro-interactions or animation suggestions"
            ]
            design_references = ["Dribbble top shots", "Awwwards winners", "Best mobile apps 2025"]
            anti_patterns = ["Generic stock photos", "Default Material/iOS templates", "Centered text with basic button"]

        elif focus_area == 'hierarchy':
            specific_changes = [
                "Increase size difference between heading and body (at least 2x)",
                "Use weight and color to establish clear levels",
                "Add more whitespace around important elements",
                "Group related elements with proximity"
            ]

        elif focus_area == 'colors':
            specific_changes = [
                "Create intentional color palette (primary + 2 accents + neutrals)",
                "Use color psychology (warm = energy, cool = trust)",
                "Add subtle gradients or color overlays",
                "Ensure 4.5:1 contrast ratio for accessibility"
            ]

        elif focus_area == 'typography':
            specific_changes = [
                "Establish clear type scale (e.g., 32/24/18/16/14)",
                "Use font weight strategically (bold for headings, regular for body)",
                "Adjust line-height for readability (1.5 for body, 1.2 for headings)",
                "Consider custom fonts or font pairing"
            ]

        elif focus_area == 'spacing':
            specific_changes = [
                "Use consistent spacing scale (8, 16, 24, 32, 48)",
                "Add more breathing room around key elements",
                "Create rhythm through repetition of spacing",
                "Use proximity to group related elements"
            ]

        return RefinementPrompt(
            focus_area=focus_area,
            specific_changes=specific_changes,
            design_references=design_references,
            anti_patterns=anti_patterns
        )

    # Placeholder assessment methods (in production, would analyze HTML/CSS)

    def _is_generic(self, html: str) -> bool:
        """Check if design appears generic"""
        generic_indicators = [
            '#2196F3',  # Default Material blue
            'font-family: Roboto',  # Default without customization
            'padding: 16px' * 5,  # Same padding everywhere
        ]
        return any(indicator in html for indicator in generic_indicators[:1])  # Simplified

    def _assess_hierarchy(self, html: str) -> float:
        """Assess visual hierarchy (1-10)"""
        # Simplified: real implementation would analyze font sizes, weights, spacing
        return 6.0

    def _assess_colors(self, html: str) -> float:
        """Assess color usage (1-10)"""
        return 6.5

    def _assess_typography(self, html: str) -> float:
        """Assess typography (1-10)"""
        return 7.0

    def _assess_spacing(self, html: str) -> float:
        """Assess spacing (1-10)"""
        return 6.5

    def _assess_platform_compliance(self, html: str, platform: str) -> float:
        """Assess platform compliance (1-10)"""
        return 8.0

    def _assess_creativity(self, html: str, screen_plan: any) -> float:
        """Assess creativity and uniqueness (1-10)"""
        # Simplified: real implementation would check for unique patterns
        return 5.5  # Start low to trigger refinement


# ============================================================================
# USAGE EXAMPLE
# ============================================================================

if __name__ == "__main__":
    from collaborative_workflow_engine import ScreenPlan, DesignSystemPlan

    enhancer = QualityEnhancer(use_skills=True)

    # Create sample screen plan
    screen_plan = ScreenPlan(
        name="Login Screen",
        type="login",
        description="User login",
        requirements=[],
        components=[],
        relationships={}
    )

    # Create sample design system
    design_system = DesignSystemPlan(
        colors={'primary': '#FF6B6B', 'mode': 'LIGHT'},
        typography={'heading_font': 'Inter'},
        spacing={'padding': '16dp'}
    )

    # Assess quality
    quality = enhancer.assess_quality(
        screen_html="<html>...</html>",
        screen_plan=screen_plan,
        platform="android"
    )

    print(f"Quality Score: {quality.overall:.1f}/10")
    print(f"Creativity: {quality.creativity:.1f}/10")
    print(f"\nIssues:")
    for issue in quality.issues:
        print(f"  • {issue}")

    print(f"\nSuggestions:")
    for suggestion in quality.suggestions:
        print(f"  • {suggestion}")

    # Refine with skills
    enhanced_prompt, history = enhancer.refine_with_skills(
        screen_plan, design_system, "android", quality, max_iterations=2
    )

    print(f"\n{'='*70}")
    print("ENHANCED PROMPT:")
    print(f"{'='*70}")
    print(enhanced_prompt)
