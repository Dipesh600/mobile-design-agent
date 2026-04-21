#!/usr/bin/env python3
"""
A/B Variant Generator
Creates multiple design variations for testing
"""

from typing import Dict, List, Tuple
from dataclasses import dataclass
from enum import Enum
import itertools

class VariationType(Enum):
    """Types of variations to generate"""
    COLOR_SCHEME = "color_scheme"
    LAYOUT = "layout"
    CTA_PLACEMENT = "cta_placement"
    TYPOGRAPHY = "typography"
    SPACING = "spacing"
    IMAGERY = "imagery"

@dataclass
class VariantConfig:
    """Configuration for a single variant"""
    variant_id: str
    variant_name: str
    changes: Dict[str, any]
    hypothesis: str
    expected_impact: str

@dataclass
class ABTestPlan:
    """Complete A/B test plan"""
    test_id: str
    screen_name: str
    control_version: str
    variants: List[VariantConfig]
    success_metrics: List[str]
    test_duration_days: int

class ABVariantGenerator:
    """
    Generates design variations for A/B testing
    """

    # Predefined variation strategies
    COLOR_VARIATIONS = {
        'high_contrast': {
            'name': 'High Contrast',
            'changes': {
                'contrast_boost': 1.2,
                'button_saturation': 1.3
            },
            'hypothesis': 'Higher contrast increases button visibility and CTR',
            'expected_impact': '+5-10% conversion rate'
        },
        'warm_palette': {
            'name': 'Warm Palette',
            'changes': {
                'hue_shift': 30,  # Shift towards orange/red
                'temperature': 'warm'
            },
            'hypothesis': 'Warm colors create urgency and drive action',
            'expected_impact': '+3-7% engagement'
        },
        'cool_palette': {
            'name': 'Cool Palette',
            'changes': {
                'hue_shift': -30,  # Shift towards blue/green
                'temperature': 'cool'
            },
            'hypothesis': 'Cool colors build trust and reduce bounce',
            'expected_impact': '+5-8% time on screen'
        },
        'monochrome': {
            'name': 'Monochrome',
            'changes': {
                'saturation': 0.2,
                'accent_pop': True
            },
            'hypothesis': 'Minimal color focuses attention on content',
            'expected_impact': '+10% content consumption'
        }
    }

    LAYOUT_VARIATIONS = {
        'centered': {
            'name': 'Center-Aligned',
            'changes': {
                'alignment': 'center',
                'button_width': 'fit-content',
                'button_alignment': 'center'
            },
            'hypothesis': 'Centered layout creates symmetry and balance',
            'expected_impact': '+3-5% aesthetic appeal'
        },
        'left_aligned': {
            'name': 'Left-Aligned',
            'changes': {
                'alignment': 'left',
                'button_width': 'full',
                'button_alignment': 'left'
            },
            'hypothesis': 'Left alignment follows natural reading pattern',
            'expected_impact': '+5-8% scan-ability'
        },
        'card_based': {
            'name': 'Card-Based',
            'changes': {
                'use_cards': True,
                'card_elevation': 4,
                'card_radius': 16
            },
            'hypothesis': 'Cards create clear content boundaries',
            'expected_impact': '+7-10% tap accuracy'
        },
        'minimal': {
            'name': 'Minimal',
            'changes': {
                'remove_dividers': True,
                'increase_whitespace': 1.5,
                'flatten': True
            },
            'hypothesis': 'Minimal design reduces cognitive load',
            'expected_impact': '+8-12% comprehension'
        }
    }

    CTA_VARIATIONS = {
        'top': {
            'name': 'CTA at Top',
            'changes': {
                'cta_position': 'top',
                'cta_sticky': False
            },
            'hypothesis': 'Top CTA captures immediate attention',
            'expected_impact': '+10-15% CTR'
        },
        'bottom_sticky': {
            'name': 'Sticky Bottom CTA',
            'changes': {
                'cta_position': 'bottom',
                'cta_sticky': True
            },
            'hypothesis': 'Sticky CTA remains accessible while scrolling',
            'expected_impact': '+15-20% conversion'
        },
        'floating': {
            'name': 'Floating Action Button',
            'changes': {
                'cta_style': 'fab',
                'cta_position': 'bottom-right'
            },
            'hypothesis': 'FAB creates strong visual affordance',
            'expected_impact': '+8-12% discoverability'
        },
        'inline': {
            'name': 'Inline CTAs',
            'changes': {
                'cta_position': 'inline',
                'multiple_ctas': True
            },
            'hypothesis': 'Contextual CTAs drive relevant actions',
            'expected_impact': '+5-10% engagement'
        }
    }

    TYPOGRAPHY_VARIATIONS = {
        'large_headings': {
            'name': 'Large Headings',
            'changes': {
                'h1_scale': 1.5,
                'h2_scale': 1.3,
                'line_height': 1.4
            },
            'hypothesis': 'Larger headings improve hierarchy and scanability',
            'expected_impact': '+5-8% content discovery'
        },
        'compact': {
            'name': 'Compact Typography',
            'changes': {
                'body_size': 14,
                'line_height': 1.3,
                'letter_spacing': -0.2
            },
            'hypothesis': 'Compact text fits more content above fold',
            'expected_impact': '+10% information density'
        },
        'serif': {
            'name': 'Serif Font',
            'changes': {
                'heading_font': 'serif',
                'body_font': 'serif',
                'font_weight': 400
            },
            'hypothesis': 'Serif fonts convey trust and tradition',
            'expected_impact': '+3-5% brand perception'
        }
    }

    def __init__(self):
        self.generated_variants = {}

    def generate_variants(
        self,
        screen_plan: any,
        variation_types: List[VariationType],
        max_variants: int = 3
    ) -> ABTestPlan:
        """
        Generate A/B test variants for a screen

        Args:
            screen_plan: ScreenPlan to create variants for
            variation_types: Types of variations to generate
            max_variants: Maximum number of variants to create

        Returns:
            ABTestPlan with all variants
        """
        print(f"\n🎨 Generating A/B variants for: {screen_plan.name}")
        print(f"   Variation types: {[v.value for v in variation_types]}")

        test_id = f"test_{screen_plan.name.lower().replace(' ', '_')}"
        variants = []

        # Generate variants for each type
        for variation_type in variation_types[:max_variants]:
            variant = self._create_variant(
                screen_plan,
                variation_type,
                variant_index=len(variants) + 1
            )
            if variant:
                variants.append(variant)

        # Determine success metrics based on screen type
        success_metrics = self._determine_metrics(screen_plan)

        test_plan = ABTestPlan(
            test_id=test_id,
            screen_name=screen_plan.name,
            control_version="A",
            variants=variants,
            success_metrics=success_metrics,
            test_duration_days=14
        )

        self._print_test_plan(test_plan)

        return test_plan

    def _create_variant(
        self,
        screen_plan: any,
        variation_type: VariationType,
        variant_index: int
    ) -> VariantConfig:
        """Create a single variant"""

        variant_letter = chr(65 + variant_index)  # B, C, D, etc.

        if variation_type == VariationType.COLOR_SCHEME:
            strategy = self._select_color_strategy(screen_plan)
            config = self.COLOR_VARIATIONS[strategy]

        elif variation_type == VariationType.LAYOUT:
            strategy = self._select_layout_strategy(screen_plan)
            config = self.LAYOUT_VARIATIONS[strategy]

        elif variation_type == VariationType.CTA_PLACEMENT:
            strategy = self._select_cta_strategy(screen_plan)
            config = self.CTA_VARIATIONS[strategy]

        elif variation_type == VariationType.TYPOGRAPHY:
            strategy = self._select_typography_strategy(screen_plan)
            config = self.TYPOGRAPHY_VARIATIONS[strategy]

        else:
            return None

        variant = VariantConfig(
            variant_id=f"{variant_letter}_{strategy}",
            variant_name=f"Variant {variant_letter}: {config['name']}",
            changes=config['changes'],
            hypothesis=config['hypothesis'],
            expected_impact=config['expected_impact']
        )

        return variant

    def _select_color_strategy(self, screen_plan: any) -> str:
        """Select best color strategy for screen type"""
        screen_type = screen_plan.type.lower() if hasattr(screen_plan, 'type') else screen_plan.name.lower()

        if 'login' in screen_type or 'signup' in screen_type:
            return 'high_contrast'  # Drive conversion
        elif 'payment' in screen_type or 'checkout' in screen_type:
            return 'cool_palette'  # Build trust
        elif 'detail' in screen_type or 'product' in screen_type:
            return 'warm_palette'  # Create urgency
        else:
            return 'monochrome'  # Focus on content

    def _select_layout_strategy(self, screen_plan: any) -> str:
        """Select best layout strategy for screen type"""
        screen_type = screen_plan.type.lower() if hasattr(screen_plan, 'type') else screen_plan.name.lower()

        if 'login' in screen_type or 'signup' in screen_type:
            return 'centered'  # Symmetry for forms
        elif 'list' in screen_type or 'feed' in screen_type:
            return 'card_based'  # Clear boundaries
        elif 'settings' in screen_type or 'profile' in screen_type:
            return 'minimal'  # Reduce clutter
        else:
            return 'left_aligned'  # Natural reading

    def _select_cta_strategy(self, screen_plan: any) -> str:
        """Select best CTA strategy for screen type"""
        screen_type = screen_plan.type.lower() if hasattr(screen_plan, 'type') else screen_plan.name.lower()

        if 'checkout' in screen_type or 'payment' in screen_type:
            return 'bottom_sticky'  # Always accessible
        elif 'list' in screen_type or 'feed' in screen_type:
            return 'floating'  # Quick action
        elif 'detail' in screen_type:
            return 'top'  # Immediate visibility
        else:
            return 'inline'  # Contextual

    def _select_typography_strategy(self, screen_plan: any) -> str:
        """Select best typography strategy for screen type"""
        screen_type = screen_plan.type.lower() if hasattr(screen_plan, 'type') else screen_plan.name.lower()

        if 'detail' in screen_type or 'article' in screen_type:
            return 'large_headings'  # Scanability
        elif 'list' in screen_type:
            return 'compact'  # Information density
        else:
            return 'serif'  # Brand perception

    def _determine_metrics(self, screen_plan: any) -> List[str]:
        """Determine success metrics based on screen type"""
        screen_type = screen_plan.type.lower() if hasattr(screen_plan, 'type') else screen_plan.name.lower()

        metrics = ['Time on Screen', 'Tap Accuracy']

        if 'login' in screen_type or 'signup' in screen_type:
            metrics.extend(['Conversion Rate', 'Form Completion Rate', 'Error Rate'])
        elif 'checkout' in screen_type or 'payment' in screen_type:
            metrics.extend(['Purchase Completion', 'Cart Abandonment', 'Payment Success Rate'])
        elif 'list' in screen_type or 'feed' in screen_type:
            metrics.extend(['Scroll Depth', 'Item Clicks', 'Engagement Rate'])
        elif 'detail' in screen_type:
            metrics.extend(['Add to Cart Rate', 'Share Rate', 'Bounce Rate'])
        else:
            metrics.extend(['Navigation Rate', 'Task Completion'])

        return metrics

    def _print_test_plan(self, plan: ABTestPlan):
        """Print A/B test plan"""
        print(f"\n   {'='*66}")
        print(f"   A/B TEST PLAN: {plan.screen_name}")
        print(f"   {'='*66}")
        print(f"   Test ID: {plan.test_id}")
        print(f"   Control: Variant A (Original)")
        print(f"   Test Variants: {len(plan.variants)}")
        print(f"   Duration: {plan.test_duration_days} days")

        print(f"\n   Variants:")
        for variant in plan.variants:
            print(f"\n   {variant.variant_name}")
            print(f"      Hypothesis: {variant.hypothesis}")
            print(f"      Expected: {variant.expected_impact}")
            print(f"      Changes: {list(variant.changes.keys())}")

        print(f"\n   Success Metrics:")
        for metric in plan.success_metrics:
            print(f"      • {metric}")

        print(f"   {'='*66}\n")

    def build_variant_prompt(
        self,
        base_prompt: str,
        variant: VariantConfig
    ) -> str:
        """
        Build Stitch prompt for a variant

        Args:
            base_prompt: Original screen prompt
            variant: VariantConfig with changes

        Returns:
            Modified prompt for variant
        """
        # Start with base prompt
        variant_prompt = base_prompt

        # Add variation instructions
        variation_instructions = "\n\n## VARIANT CHANGES:\n"

        for change_key, change_value in variant.changes.items():
            if change_key == 'contrast_boost':
                variation_instructions += f"- Increase color contrast by {(change_value - 1) * 100:.0f}%\n"

            elif change_key == 'button_saturation':
                variation_instructions += f"- Boost button color saturation by {(change_value - 1) * 100:.0f}%\n"

            elif change_key == 'hue_shift':
                direction = 'warmer (orange/red)' if change_value > 0 else 'cooler (blue/green)'
                variation_instructions += f"- Shift color palette {abs(change_value)}° {direction}\n"

            elif change_key == 'alignment':
                variation_instructions += f"- Align all content {change_value}\n"

            elif change_key == 'use_cards':
                variation_instructions += f"- Use card-based layout with elevation and shadows\n"

            elif change_key == 'cta_position':
                variation_instructions += f"- Place primary CTA at {change_value}\n"

            elif change_key == 'cta_sticky':
                if change_value:
                    variation_instructions += f"- Make CTA sticky/fixed while scrolling\n"

            elif change_key == 'cta_style' and change_value == 'fab':
                variation_instructions += f"- Use Floating Action Button style for primary CTA\n"

            elif change_key == 'h1_scale':
                variation_instructions += f"- Scale H1 headings by {change_value}x\n"

            elif change_key == 'body_size':
                variation_instructions += f"- Use {change_value}px for body text\n"

        variant_prompt += variation_instructions

        return variant_prompt

    def generate_multivariate_test(
        self,
        screen_plan: any,
        variation_types: List[VariationType]
    ) -> List[VariantConfig]:
        """
        Generate multivariate test (all combinations)

        Args:
            screen_plan: ScreenPlan
            variation_types: Types to combine

        Returns:
            List of all variant combinations
        """
        print(f"\n🔬 Generating multivariate test for: {screen_plan.name}")

        strategies = []

        for variation_type in variation_types:
            if variation_type == VariationType.COLOR_SCHEME:
                strategies.append(list(self.COLOR_VARIATIONS.keys()))
            elif variation_type == VariationType.LAYOUT:
                strategies.append(list(self.LAYOUT_VARIATIONS.keys()))
            elif variation_type == VariationType.CTA_PLACEMENT:
                strategies.append(list(self.CTA_VARIATIONS.keys()))
            elif variation_type == VariationType.TYPOGRAPHY:
                strategies.append(list(self.TYPOGRAPHY_VARIATIONS.keys()))

        # Generate all combinations
        all_combinations = list(itertools.product(*strategies))

        variants = []
        for i, combination in enumerate(all_combinations[:8]):  # Limit to 8 variants
            # Merge changes from all strategies
            merged_changes = {}
            merged_hypothesis = []
            variant_name_parts = []

            for j, strategy_key in enumerate(combination):
                variation_type = variation_types[j]

                if variation_type == VariationType.COLOR_SCHEME:
                    config = self.COLOR_VARIATIONS[strategy_key]
                elif variation_type == VariationType.LAYOUT:
                    config = self.LAYOUT_VARIATIONS[strategy_key]
                elif variation_type == VariationType.CTA_PLACEMENT:
                    config = self.CTA_VARIATIONS[strategy_key]
                elif variation_type == VariationType.TYPOGRAPHY:
                    config = self.TYPOGRAPHY_VARIATIONS[strategy_key]

                merged_changes.update(config['changes'])
                merged_hypothesis.append(config['hypothesis'])
                variant_name_parts.append(config['name'])

            variant = VariantConfig(
                variant_id=f"mv_{i+1}",
                variant_name=f"MV{i+1}: {' + '.join(variant_name_parts)}",
                changes=merged_changes,
                hypothesis=' AND '.join(merged_hypothesis),
                expected_impact=f"Combined effect of {len(variation_types)} factors"
            )

            variants.append(variant)

        print(f"   ✅ Generated {len(variants)} multivariate combinations")

        return variants


# ============================================================================
# USAGE EXAMPLE
# ============================================================================

if __name__ == "__main__":
    from collaborative_workflow_engine import ScreenPlan

    generator = ABVariantGenerator()

    # Create sample screen plan
    screen_plan = ScreenPlan(
        name="Product Detail",
        type="detail",
        description="Product detail page with hero image",
        requirements=[],
        components=[],
        relationships={}
    )

    # Generate A/B variants
    test_plan = generator.generate_variants(
        screen_plan,
        variation_types=[
            VariationType.COLOR_SCHEME,
            VariationType.CTA_PLACEMENT,
            VariationType.LAYOUT
        ],
        max_variants=3
    )

    # Build variant prompts
    base_prompt = "Create a product detail screen with hero image, title, price, and buy button"

    for variant in test_plan.variants:
        print(f"\n{'='*70}")
        print(f"PROMPT FOR {variant.variant_name}")
        print(f"{'='*70}")
        variant_prompt = generator.build_variant_prompt(base_prompt, variant)
        print(variant_prompt)
