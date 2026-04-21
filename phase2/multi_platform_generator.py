#!/usr/bin/env python3
"""
Multi-Platform Generator
Generates Android + iOS designs simultaneously with platform-specific optimizations
"""

from typing import Dict, List, Tuple
from dataclasses import dataclass
import threading
import queue

@dataclass
class PlatformDesignPlan:
    """Platform-specific design plan"""
    platform: str  # android or ios
    design_system: any
    screen_plans: List[any]
    platform_guidelines: Dict[str, str]
    platform_components: Dict[str, str]

@dataclass
class MultiPlatformProject:
    """Multi-platform project structure"""
    project_name: str
    android_project_id: str
    ios_project_id: str
    android_screens: List[any]
    ios_screens: List[any]
    shared_design_tokens: Dict[str, str]

class MultiPlatformGenerator:
    """
    Generates designs for both Android and iOS simultaneously
    Ensures consistency while respecting platform conventions
    """

    # Platform-specific design guidelines
    ANDROID_GUIDELINES = {
        'design_system': 'Material Design 3',
        'spacing_unit': 'dp',
        'corner_radius': '16dp (large), 12dp (medium), 8dp (small)',
        'elevation': 'Use elevation for hierarchy (0dp, 1dp, 3dp, 6dp)',
        'navigation': 'Bottom Navigation Bar or Navigation Drawer',
        'navigation_height': '56dp',
        'toolbar_height': '56dp',
        'fab_size': '56dp',
        'touch_target': '48dp minimum',
        'typography': 'Roboto, Roboto Flex',
        'heading_scale': 'Display (45sp), Headline (32sp), Title (22sp), Body (16sp)',
        'icon_style': 'Material Icons (filled or outlined)',
        'animation': 'Material motion system (300ms standard, 375ms emphasized)',
        'color_system': 'Material You dynamic color',
        'button_style': 'Filled, Outlined, Text, Elevated',
        'card_style': 'Elevated cards with shadow',
        'list_style': 'Single-line (48dp), Two-line (64dp), Three-line (88dp)'
    }

    IOS_GUIDELINES = {
        'design_system': 'iOS Human Interface Guidelines',
        'spacing_unit': 'pt',
        'corner_radius': '10pt (standard), 14pt (large)',
        'elevation': 'Avoid shadows, use translucency and layers',
        'navigation': 'Tab Bar or Navigation Bar',
        'navigation_height': '83pt (with safe area)',
        'toolbar_height': '44pt',
        'fab_size': 'N/A (use toolbar buttons instead)',
        'touch_target': '44pt minimum',
        'typography': 'SF Pro, SF Pro Text, SF Pro Display',
        'heading_scale': 'Large Title (34pt), Title 1 (28pt), Title 2 (22pt), Body (17pt)',
        'icon_style': 'SF Symbols (2.0+)',
        'animation': 'Spring animations (0.3s duration, 0.8 damping)',
        'color_system': 'Semantic colors (adaptive for light/dark)',
        'button_style': 'Filled, Tinted, Gray, Plain',
        'card_style': 'Rounded cards with subtle shadow or border',
        'list_style': 'Standard height (44pt), Subtitle (subtitle below)'
    }

    # Component mapping between platforms
    COMPONENT_MAPPING = {
        # Navigation
        'bottom_navigation': {
            'android': 'Bottom Navigation Bar (56dp height, 3-5 items)',
            'ios': 'Tab Bar (49pt height, max 5 items)'
        },
        'top_app_bar': {
            'android': 'Top App Bar (56dp, with elevation)',
            'ios': 'Navigation Bar (44pt, translucent)'
        },
        'fab': {
            'android': 'Floating Action Button (56dp, circular)',
            'ios': 'Toolbar button or + button in navigation bar'
        },

        # Buttons
        'primary_button': {
            'android': 'Filled Button (48dp height, 16dp corner radius)',
            'ios': 'Filled Button (44pt height, 10pt corner radius)'
        },
        'secondary_button': {
            'android': 'Outlined Button (48dp height)',
            'ios': 'Tinted Button (44pt height)'
        },

        # Lists
        'list_item': {
            'android': 'List item with 16dp padding, 72dp height (two-line)',
            'ios': 'List row with standard height 44pt, inset style'
        },

        # Cards
        'card': {
            'android': 'Material Card with elevation (8dp corner radius)',
            'ios': 'Rounded rectangle with subtle shadow (10pt corner radius)'
        },

        # Inputs
        'text_input': {
            'android': 'Outlined TextField (56dp height, 4dp corner radius)',
            'ios': 'Text Field with rounded background (44pt height, 10pt radius)'
        },

        # Dialogs
        'dialog': {
            'android': 'Material Dialog (centered, 280dp width)',
            'ios': 'Alert or Action Sheet (centered or bottom sheet)'
        },

        # Switches
        'toggle': {
            'android': 'Material Switch',
            'ios': 'Toggle (UISwitch style)'
        }
    }

    def __init__(self, stitch_client: any):
        self.stitch = stitch_client

    def create_multi_platform_design(
        self,
        app_name: str,
        app_description: str,
        design_style: str,
        primary_color: str,
        theme_mode: str,
        screen_types: List[str],
        navigation_pattern: str,
        special_features: str,
        additional_requirements: str
    ) -> MultiPlatformProject:
        """
        Generate designs for both platforms simultaneously

        Returns:
            MultiPlatformProject with both platform projects
        """
        print("\n" + "="*70)
        print("🌍 MULTI-PLATFORM DESIGN GENERATION")
        print("="*70)
        print(f"   App: {app_name}")
        print(f"   Platforms: Android + iOS")
        print(f"   Screens: {len(screen_types)}")

        # Create platform-specific design plans
        android_plan = self._create_platform_plan(
            'android', app_name, app_description, design_style,
            primary_color, theme_mode, screen_types,
            navigation_pattern, special_features, additional_requirements
        )

        ios_plan = self._create_platform_plan(
            'ios', app_name, app_description, design_style,
            primary_color, theme_mode, screen_types,
            navigation_pattern, special_features, additional_requirements
        )

        # Create projects in parallel
        print("\n📱 Creating platform projects in parallel...")

        android_result = {}
        ios_result = {}
        result_queue = queue.Queue()

        def generate_platform(platform_plan, platform_name):
            """Thread worker for platform generation"""
            try:
                project_id = self.stitch.create_project(f"{app_name} ({platform_name})")
                result_queue.put((platform_name, 'project_id', project_id))
            except Exception as e:
                print(f"   ❌ {platform_name} project creation failed: {e}")
                result_queue.put((platform_name, 'error', str(e)))

        # Start threads
        android_thread = threading.Thread(
            target=generate_platform,
            args=(android_plan, 'Android')
        )
        ios_thread = threading.Thread(
            target=generate_platform,
            args=(ios_plan, 'iOS')
        )

        android_thread.start()
        ios_thread.start()

        # Wait for both threads
        android_thread.join()
        ios_thread.join()

        # Collect results
        while not result_queue.empty():
            platform_name, key, value = result_queue.get()
            if platform_name == 'Android':
                android_result[key] = value
            else:
                ios_result[key] = value

        if 'error' in android_result or 'error' in ios_result:
            print("   ❌ Platform project creation failed")
            return None

        android_project_id = android_result.get('project_id')
        ios_project_id = ios_result.get('project_id')

        print(f"   ✅ Android project: {android_project_id}")
        print(f"   ✅ iOS project: {ios_project_id}")

        # Generate screens for both platforms
        print("\n📐 Generating screens for both platforms...")

        android_screens = self._generate_platform_screens(
            android_project_id, android_plan, 'android'
        )

        ios_screens = self._generate_platform_screens(
            ios_project_id, ios_plan, 'ios'
        )

        # Extract shared design tokens
        shared_tokens = self._extract_shared_tokens(android_plan, ios_plan)

        project = MultiPlatformProject(
            project_name=app_name,
            android_project_id=android_project_id,
            ios_project_id=ios_project_id,
            android_screens=android_screens,
            ios_screens=ios_screens,
            shared_design_tokens=shared_tokens
        )

        self._print_summary(project)

        return project

    def _create_platform_plan(
        self,
        platform: str,
        app_name: str,
        app_description: str,
        design_style: str,
        primary_color: str,
        theme_mode: str,
        screen_types: List[str],
        navigation_pattern: str,
        special_features: str,
        additional_requirements: str
    ) -> PlatformDesignPlan:
        """Create platform-specific design plan"""

        from collaborative_workflow_engine import StrategicPlanner

        planner = StrategicPlanner()

        # Create platform-specific design system
        design_system = planner.create_design_system_plan(
            app_name, platform, design_style, primary_color, theme_mode
        )

        # Adapt typography for platform
        if platform == 'android':
            design_system.typography['heading_font'] = 'Roboto'
            design_system.typography['body_font'] = 'Roboto'
            design_system.typography['platform'] = 'android'
            design_system.spacing['padding'] = '16dp'
        else:
            design_system.typography['heading_font'] = 'SF Pro Display'
            design_system.typography['body_font'] = 'SF Pro Text'
            design_system.typography['platform'] = 'ios'
            design_system.spacing['padding'] = '16pt'

        # Create screen plans with platform-specific adaptations
        screen_plans = planner.plan_screens(
            app_description, screen_types, platform,
            navigation_pattern, special_features, additional_requirements
        )

        # Add platform-specific requirements to each screen
        for screen_plan in screen_plans:
            self._add_platform_requirements(screen_plan, platform)

        guidelines = self.ANDROID_GUIDELINES if platform == 'android' else self.IOS_GUIDELINES

        return PlatformDesignPlan(
            platform=platform,
            design_system=design_system,
            screen_plans=screen_plans,
            platform_guidelines=guidelines,
            platform_components=self._get_platform_components(screen_types, platform)
        )

    def _add_platform_requirements(self, screen_plan: any, platform: str):
        """Add platform-specific requirements to screen plan"""

        # Add platform guidelines
        if platform == 'android':
            screen_plan.requirements.extend([
                "Follow Material Design 3 guidelines",
                "Use 8dp spacing grid",
                "Minimum touch target: 48dp",
                "Use Material elevation for hierarchy",
                "Use Roboto font family"
            ])
        else:
            screen_plan.requirements.extend([
                "Follow iOS Human Interface Guidelines",
                "Use 8pt spacing grid",
                "Minimum touch target: 44pt",
                "Use SF Pro font family",
                "Support safe area insets",
                "Use iOS-style navigation patterns"
            ])

        # Map components to platform equivalents
        screen_type = screen_plan.type.lower()

        if 'list' in screen_type:
            component_key = 'list_item'
            if component_key in self.COMPONENT_MAPPING:
                platform_component = self.COMPONENT_MAPPING[component_key][platform]
                screen_plan.requirements.append(f"List items: {platform_component}")

        if 'navigation' in screen_plan.components or 'nav' in screen_type:
            if 'bottom' in screen_type or 'tab' in screen_type:
                component_key = 'bottom_navigation'
                if component_key in self.COMPONENT_MAPPING:
                    platform_component = self.COMPONENT_MAPPING[component_key][platform]
                    screen_plan.requirements.append(f"Navigation: {platform_component}")

    def _get_platform_components(self, screen_types: List[str], platform: str) -> Dict[str, str]:
        """Get platform-specific component mapping"""
        components = {}

        for screen_type in screen_types:
            screen_type_lower = screen_type.lower()

            # Map common components
            if 'list' in screen_type_lower:
                components['list_item'] = self.COMPONENT_MAPPING['list_item'][platform]
                components['card'] = self.COMPONENT_MAPPING['card'][platform]

            if 'detail' in screen_type_lower:
                components['card'] = self.COMPONENT_MAPPING['card'][platform]
                components['primary_button'] = self.COMPONENT_MAPPING['primary_button'][platform]

            if any(x in screen_type_lower for x in ['login', 'signup', 'form']):
                components['text_input'] = self.COMPONENT_MAPPING['text_input'][platform]
                components['primary_button'] = self.COMPONENT_MAPPING['primary_button'][platform]

        return components

    def _generate_platform_screens(
        self,
        project_id: str,
        platform_plan: PlatformDesignPlan,
        platform: str
    ) -> List[any]:
        """Generate screens for a platform"""

        print(f"\n   🎨 Generating {platform.upper()} screens...")

        from collaborative_workflow_engine import StrategicPlanner, GeneratedScreen

        planner = StrategicPlanner()
        screens = []

        for i, screen_plan in enumerate(platform_plan.screen_plans, 1):
            print(f"      {i}/{len(platform_plan.screen_plans)}: {screen_plan.name}")

            # Build platform-specific prompt
            prompt = planner.build_stitch_prompt(
                screen_plan,
                platform_plan.design_system,
                platform
            )

            # Add platform guidelines to prompt
            prompt += f"\n\nPlatform: {platform_plan.platform_guidelines['design_system']}"
            prompt += f"\nSpacing: {platform_plan.platform_guidelines['spacing_unit']}"
            prompt += f"\nTouch Targets: {platform_plan.platform_guidelines['touch_target']}"

            # Generate screen
            screen_data = self.stitch.generate_screen(project_id, prompt, "MOBILE")

            if screen_data:
                generated = GeneratedScreen(
                    screen_id=screen_data.get('id', ''),
                    title=screen_data.get('title', screen_plan.name),
                    screenshot_url=screen_data.get('screenshot', {}).get('downloadUrl', ''),
                    html_url=screen_data.get('htmlCode', {}).get('downloadUrl', ''),
                    plan=screen_plan,
                    iteration=1,
                    approved=True,
                    notes=f"{platform.upper()} design"
                )
                screens.append(generated)

        print(f"      ✅ {len(screens)} {platform.upper()} screens generated")

        return screens

    def _extract_shared_tokens(
        self,
        android_plan: PlatformDesignPlan,
        ios_plan: PlatformDesignPlan
    ) -> Dict[str, str]:
        """Extract design tokens shared between platforms"""

        shared = {}

        # Shared colors (same hex values)
        android_colors = android_plan.design_system.colors
        ios_colors = ios_plan.design_system.colors

        for key in ['primary', 'secondary', 'accent', 'background', 'text_primary']:
            if key in android_colors and key in ios_colors:
                if android_colors[key] == ios_colors[key]:
                    shared[f'color_{key}'] = android_colors[key]

        # Shared spacing scale (logical values, platform units differ)
        shared['spacing_scale'] = '8 (8dp on Android, 8pt on iOS)'

        # Shared typography scale (logical sizes)
        shared['typography_scale'] = 'Heading 1: 32, Heading 2: 24, Body: 16, Caption: 14'

        # Shared corner radius (logical values)
        shared['corner_radius_large'] = '16 (16dp on Android, 14pt on iOS)'
        shared['corner_radius_medium'] = '12 (12dp on Android, 10pt on iOS)'
        shared['corner_radius_small'] = '8 (8dp on Android, 8pt on iOS)'

        return shared

    def _print_summary(self, project: MultiPlatformProject):
        """Print multi-platform project summary"""

        print("\n" + "="*70)
        print("✅ MULTI-PLATFORM GENERATION COMPLETE")
        print("="*70)

        print(f"\n📦 Project: {project.project_name}")

        print(f"\n🤖 Android:")
        print(f"   Project ID: {project.android_project_id}")
        print(f"   Screens: {len(project.android_screens)}")
        print(f"   URL: https://labs.google/stitch/project/{project.android_project_id}")

        print(f"\n🍎 iOS:")
        print(f"   Project ID: {project.ios_project_id}")
        print(f"   Screens: {len(project.ios_screens)}")
        print(f"   URL: https://labs.google/stitch/project/{project.ios_project_id}")

        print(f"\n🎨 Shared Design Tokens:")
        for key, value in project.shared_design_tokens.items():
            print(f"   {key}: {value}")

        print("\n" + "="*70 + "\n")

    def generate_cross_platform_documentation(
        self,
        project: MultiPlatformProject
    ) -> str:
        """Generate documentation showing platform differences"""

        doc = f"""# Multi-Platform Design Documentation
## {project.project_name}

### Platform Projects

**Android Project**
- Project ID: {project.android_project_id}
- Screens: {len(project.android_screens)}
- Design System: Material Design 3
- URL: https://labs.google/stitch/project/{project.android_project_id}

**iOS Project**
- Project ID: {project.ios_project_id}
- Screens: {len(project.ios_screens)}
- Design System: iOS Human Interface Guidelines
- URL: https://labs.google/stitch/project/{project.ios_project_id}

### Shared Design Tokens

"""
        for key, value in project.shared_design_tokens.items():
            doc += f"- **{key}**: {value}\n"

        doc += "\n### Platform Differences\n\n"
        doc += "| Component | Android | iOS |\n"
        doc += "|-----------|---------|-----|\n"

        for component_key, platforms in self.COMPONENT_MAPPING.items():
            doc += f"| {component_key.replace('_', ' ').title()} | {platforms['android']} | {platforms['ios']} |\n"

        doc += "\n### Screen Mapping\n\n"
        doc += "| Screen | Android | iOS |\n"
        doc += "|--------|---------|-----|\n"

        for i, (android_screen, ios_screen) in enumerate(zip(project.android_screens, project.ios_screens)):
            android_name = android_screen.title if hasattr(android_screen, 'title') else f"Screen {i+1}"
            ios_name = ios_screen.title if hasattr(ios_screen, 'title') else f"Screen {i+1}"
            doc += f"| {android_name} | ✅ | ✅ |\n"

        return doc


# ============================================================================
# USAGE EXAMPLE
# ============================================================================

if __name__ == "__main__":
    from collaborative_workflow_engine import StitchClient

    # Initialize
    stitch = StitchClient()
    generator = MultiPlatformGenerator(stitch)

    # Generate multi-platform design
    project = generator.create_multi_platform_design(
        app_name="Fitness Tracker",
        app_description="Track workouts and nutrition",
        design_style="modern",
        primary_color="#FF6B35",
        theme_mode="LIGHT",
        screen_types=["login", "dashboard", "workout_list", "workout_detail"],
        navigation_pattern="bottom_navigation",
        special_features="Charts and progress tracking",
        additional_requirements="Motivational design"
    )

    # Generate documentation
    if project:
        doc = generator.generate_cross_platform_documentation(project)
        print(doc)
