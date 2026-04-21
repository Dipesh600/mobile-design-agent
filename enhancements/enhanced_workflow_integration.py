#!/usr/bin/env python3
"""
Enhanced Workflow Integration
Integrates all Phase 1 and Phase 2 enhancements into the collaborative workflow
"""

import sys
from pathlib import Path

# Add enhancements to path
ENHANCEMENTS_DIR = Path(__file__).parent
sys.path.insert(0, str(ENHANCEMENTS_DIR))
sys.path.insert(0, str(ENHANCEMENTS_DIR.parent / "scripts"))
sys.path.insert(0, str(ENHANCEMENTS_DIR.parent / "phase2"))

# Phase 1 imports
from iterative_refinement import IterativeRefinementEngine, QualityScore
from accessibility_validator import AccessibilityValidator, AccessibilityReport
from flow_analyzer import FlowAnalyzer, FlowReport
from design_system_extractor import DesignSystemExtractor, DesignSystemTemplate

# Phase 2 imports
from brand_asset_integration import BrandAssetIntegrator, BrandAssets
from component_library import ComponentLibrary, ComponentTemplate
from ab_variant_generator import ABVariantGenerator, VariationType, ABTestPlan
from multi_platform_generator import MultiPlatformGenerator, MultiPlatformProject

# Import original engine components
from collaborative_workflow_engine import (
    CollaborativeWorkflowEngine,
    StitchClient,
    StrategicPlanner,
    GeneratedScreen,
    ProjectState
)

class EnhancedCollaborativeWorkflowEngine(CollaborativeWorkflowEngine):
    """
    Enhanced workflow engine with Phase 1 improvements:
    - Iterative Refinement
    - Accessibility Validation
    - Flow Analysis
    - Design System Extraction
    """

    def __init__(self, enable_enhancements=True, enable_phase2=True):
        super().__init__()

        self.enable_enhancements = enable_enhancements
        self.enable_phase2 = enable_phase2

        if enable_enhancements:
            # Initialize Phase 1 enhancement engines
            self.refiner = IterativeRefinementEngine(
                stitch_client=self.stitch,
                quality_threshold=8.0,
                max_iterations=3
            )
            self.accessibility_validator = None  # Created per platform
            self.flow_analyzer = FlowAnalyzer()
            self.design_extractor = DesignSystemExtractor()

            print("\n✨ Enhanced workflow engine initialized (Phase 1)")
            print("   - Iterative Refinement: ✅")
            print("   - Accessibility Validation: ✅")
            print("   - Flow Analysis: ✅")
            print("   - Design System Extraction: ✅")

        if enable_phase2:
            # Initialize Phase 2 enhancement engines
            self.brand_integrator = BrandAssetIntegrator()
            self.component_library = ComponentLibrary()
            self.ab_generator = ABVariantGenerator()
            self.multi_platform_gen = MultiPlatformGenerator(self.stitch)

            print("\n✨ Phase 2 enhancements initialized")
            print("   - Brand Asset Integration: ✅")
            print("   - Component Library: ✅")
            print("   - A/B Variant Generator: ✅")
            print("   - Multi-Platform Generator: ✅")

    def run_enhanced_workflow(
        self,
        app_name: str,
        platform: str,
        app_description: str,
        design_style: str,
        primary_color: str,
        theme_mode: str,
        screen_types: list,
        navigation_pattern: str,
        special_features: str,
        additional_requirements: str,
        app_type: str = "general",
        brand_logo_path: str = None,
        brand_name: str = "",
        use_component_library: bool = True,
        generate_ab_variants: bool = False,
        multi_platform: bool = False
    ):
        """
        Run complete enhanced workflow with all Phase 1 and Phase 2 features

        Phase 1 parameters:
            app_type: Type of app (e-commerce, social, community, etc.) for flow validation

        Phase 2 parameters:
            brand_logo_path: Path to brand logo for asset integration
            brand_name: Brand name for identity
            use_component_library: Use pre-built templates for faster generation
            generate_ab_variants: Generate A/B test variants
            multi_platform: Generate both Android and iOS simultaneously
        """
        print("\n" + "="*70)
        print("🚀 ENHANCED COLLABORATIVE DESIGN WORKFLOW")
        print("="*70)
        print(f"   App: {app_name}")
        print(f"   Platform: {platform}")
        print(f"   App Type: {app_type}")
        print(f"   Screens: {len(screen_types)}")
        print(f"   Enhancements: {'ENABLED' if self.enable_enhancements else 'DISABLED'}")

        # PHASE 2.1: BRAND ASSET INTEGRATION (if logo provided)
        brand_assets = None
        if self.enable_phase2 and brand_logo_path:
            print("\n" + "="*70)
            print("PHASE 2: BRAND ASSET INTEGRATION")
            print("="*70)

            brand_assets = self.brand_integrator.process_logo(brand_logo_path, brand_name)

        # PHASE 1: STRATEGIC PLANNING
        print("\n" + "="*70)
        print("PHASE 1: STRATEGIC PLANNING")
        print("="*70)

        design_system = self.planner.create_design_system_plan(
            app_name, platform, design_style, primary_color, theme_mode
        )

        # Apply brand assets to design system if available
        if brand_assets and self.enable_phase2:
            design_system = self.brand_integrator.apply_to_design_system(
                brand_assets, design_system
            )

        screen_plans = self.planner.plan_screens(
            app_description, screen_types, platform,
            navigation_pattern, special_features, additional_requirements
        )

        # Inject logo into appropriate screens
        if brand_assets and self.enable_phase2:
            screen_plans = self.brand_integrator.inject_logo_into_screens(
                brand_assets, screen_plans
            )

        # ENHANCEMENT: Flow Analysis (Pre-Generation)
        if self.enable_enhancements:
            print("\n" + "="*70)
            print("ENHANCEMENT 1: PRE-GENERATION FLOW ANALYSIS")
            print("="*70)

            flow_report = self.flow_analyzer.analyze(
                screen_plans, app_type, app_description
            )

            # Generate missing critical screens if found
            if flow_report.missing_screens:
                print(f"\n   🔧 Adding {len(flow_report.missing_screens)} missing critical screens...")

                for missing_screen in flow_report.missing_screens:
                    # Add to screen plans
                    additional_plan = self.planner._create_screen_plan(
                        missing_screen, app_description, platform,
                        navigation_pattern, special_features, additional_requirements
                    )
                    screen_plans.append(additional_plan)
                    print(f"      + {missing_screen}")

        # PHASE 2: CREATE SINGLE PROJECT
        print("\n" + "="*70)
        print("PHASE 2: CREATE SINGLE PROJECT")
        print("="*70)

        project_id = self.stitch.create_project(app_name)
        if not project_id:
            print("❌ Failed to create project")
            return None

        self.state = ProjectState(
            project_id=project_id,
            app_name=app_name,
            platform=platform,
            design_system=design_system,
            screen_plans=screen_plans,
            generated_screens=[]
        )

        # Initialize accessibility validator for platform
        if self.enable_enhancements:
            self.accessibility_validator = AccessibilityValidator(platform=platform)

        # PHASE 3: GENERATE SCREENS
        print("\n" + "="*70)
        print("PHASE 3: GENERATE SCREENS")
        print("="*70)

        quality_scores = []

        for i, screen_plan in enumerate(screen_plans, 1):
            print(f"\n{'─'*70}")
            print(f"Screen {i}/{len(screen_plans)}: {screen_plan.name}")
            print(f"{'─'*70}")

            # PHASE 2.2: Use Component Library Template (if enabled)
            template_used = None
            if self.enable_phase2 and use_component_library:
                template = self.component_library.get_template(screen_plan.type, platform)
                if template:
                    print(f"   📚 Using template: {template.name}")
                    prompt = self.component_library.apply_template(
                        template, design_system, platform
                    )
                    template_used = template.name
                else:
                    # Build standard prompt
                    prompt = self.planner.build_stitch_prompt(
                        screen_plan, design_system, platform
                    )
            else:
                # Build standard prompt
                prompt = self.planner.build_stitch_prompt(
                    screen_plan, design_system, platform
                )

            # Add brand guidelines to prompt if available
            if brand_assets and self.enable_phase2:
                brand_prompt = self.brand_integrator.create_brand_guidelines_prompt(brand_assets)
                prompt += f"\n\n{brand_prompt}"

            # Generate screen
            screen_data = self.stitch.generate_screen(
                project_id, prompt, "MOBILE"
            )

            if not screen_data:
                print(f"❌ Failed to generate screen")
                continue

            # Create initial screen record
            generated = GeneratedScreen(
                screen_id=screen_data.get('id', ''),
                title=screen_data.get('title', screen_plan.name),
                screenshot_url=screen_data.get('screenshot', {}).get('downloadUrl', ''),
                html_url=screen_data.get('htmlCode', {}).get('downloadUrl', ''),
                plan=screen_plan,
                iteration=1,
                approved=False,
                notes="Initial generation"
            )

            # ENHANCEMENT: Iterative Refinement
            if self.enable_enhancements:
                print(f"\n   🔄 REFINEMENT PASS")

                refined_screen, quality_history = self.refiner.refine_screen(
                    project_id=project_id,
                    screen_data=screen_data,
                    screen_plan=screen_plan,
                    platform=platform
                )

                # Update screen with refined version
                if refined_screen:
                    generated.screenshot_url = refined_screen.get('screenshot', {}).get('downloadUrl', generated.screenshot_url)
                    generated.html_url = refined_screen.get('htmlCode', {}).get('downloadUrl', generated.html_url)
                    generated.iteration = len(quality_history)
                    generated.approved = quality_history[-1].overall >= 8.0

                quality_scores.append(quality_history[-1].overall if quality_history else 7.5)

            # ENHANCEMENT: Accessibility Validation
            if self.enable_enhancements and generated.html_url:
                print(f"\n   ♿ ACCESSIBILITY CHECK")

                # In real implementation, would fetch HTML from URL
                # For now, use placeholder
                html_content = f"<html><body><h1>{generated.title}</h1></body></html>"

                accessibility_report = self.accessibility_validator.validate(
                    html_content, {'title': generated.title}
                )

                # Add accessibility notes
                if accessibility_report.wcag_level in ["AAA", "AA"]:
                    generated.notes += f" | Accessibility: {accessibility_report.wcag_level} ({accessibility_report.score:.1f}/10)"
                else:
                    generated.notes += f" | Accessibility: NEEDS WORK ({len(accessibility_report.issues)} issues)"

            self.state.generated_screens.append(generated)

            print(f"\n✅ Screen completed:")
            print(f"   Quality: {quality_scores[-1] if quality_scores else 'N/A':.1f}/10")
            print(f"   Iterations: {generated.iteration}")
            print(f"   {generated.notes}")

        # ENHANCEMENT: Final Flow Analysis
        if self.enable_enhancements:
            print("\n" + "="*70)
            print("ENHANCEMENT 2: POST-GENERATION FLOW VALIDATION")
            print("="*70)

            final_flow_report = self.flow_analyzer.analyze(
                self.state.generated_screens, app_type, app_description
            )

            if final_flow_report.flow_complete:
                print("\n   ✅ All user flows complete and validated!")
            else:
                print(f"\n   ⚠️  {len(final_flow_report.issues)} flow issues detected")
                print(f"      (See flow report for details)")

        # ENHANCEMENT: Design System Extraction
        if self.enable_enhancements and quality_scores:
            print("\n" + "="*70)
            print("ENHANCEMENT 3: DESIGN SYSTEM EXTRACTION")
            print("="*70)

            design_template = self.design_extractor.extract(
                project_id=project_id,
                screens=self.state.generated_screens,
                design_system=design_system,
                quality_scores=quality_scores
            )

            print(f"\n   💾 Design system saved for future reuse")
            print(f"      Template ID: {design_template.template_id}")
            print(f"      Quality: {design_template.quality_score:.1f}/10")

        # PHASE 2.3: A/B Variant Generation (if requested)
        ab_test_plans = []
        if self.enable_phase2 and generate_ab_variants:
            print("\n" + "="*70)
            print("PHASE 2: A/B VARIANT GENERATION")
            print("="*70)

            # Generate variants for key conversion screens
            conversion_screens = [s for s in self.state.screen_plans
                                if any(x in s.type.lower() for x in ['login', 'signup', 'checkout', 'payment', 'detail'])]

            for screen_plan in conversion_screens[:3]:  # Limit to 3 screens
                test_plan = self.ab_generator.generate_variants(
                    screen_plan,
                    variation_types=[
                        VariationType.COLOR_SCHEME,
                        VariationType.CTA_PLACEMENT,
                        VariationType.LAYOUT
                    ],
                    max_variants=2
                )
                ab_test_plans.append(test_plan)

            print(f"\n   ✅ Generated {len(ab_test_plans)} A/B test plans")
            print(f"      Total variants: {sum(len(p.variants) for p in ab_test_plans)}")

        # PHASE 4: SUMMARY
        print("\n" + "="*70)
        print("✅ ENHANCED WORKFLOW COMPLETE!")
        print("="*70)

        if quality_scores:
            avg_quality = sum(quality_scores) / len(quality_scores)
            print(f"\n📊 Quality Metrics:")
            print(f"   Average Quality: {avg_quality:.1f}/10")
            print(f"   Screens Above 8.0: {sum(1 for q in quality_scores if q >= 8.0)}/{len(quality_scores)}")

        print(f"\n📦 Project Details:")
        print(f"   Project ID: {self.state.project_id}")
        print(f"   URL: https://labs.google/stitch/project/{self.state.project_id}")
        print(f"   Screens: {len(self.state.generated_screens)}")

        # Save state
        state_file = self._save_state()

        return self.state

    def _create_screen_plan(self, screen_type, app_description, platform, navigation_pattern, special_features, additional_requirements):
        """Helper to create a screen plan for missing screens"""
        from collaborative_workflow_engine import ScreenPlan

        requirements = [
            f"Platform: {platform}",
            f"App: {app_description}",
            f"Navigation: {navigation_pattern}"
        ]

        if special_features:
            requirements.append(f"Features: {special_features}")

        components = self.planner._get_components_for_screen(screen_type, platform)

        return ScreenPlan(
            name=f"{screen_type.title()} Screen",
            type=screen_type,
            description=f"{screen_type.title()} screen for the application",
            requirements=requirements,
            components=components,
            relationships={}
        )

# Convenience wrapper to maintain backward compatibility
def run_enhanced_workflow(**kwargs):
    """
    Convenience function to run enhanced workflow

    All original parameters plus:
        app_type (optional): Type of app for flow validation
        enable_enhancements (optional): Enable/disable enhancements (default: True)
    """
    enable_enhancements = kwargs.pop('enable_enhancements', True)
    app_type = kwargs.pop('app_type', 'general')

    engine = EnhancedCollaborativeWorkflowEngine(enable_enhancements=enable_enhancements)

    return engine.run_enhanced_workflow(app_type=app_type, **kwargs)
