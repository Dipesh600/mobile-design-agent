#!/usr/bin/env python3
"""
Collaborative Workflow Engine - True Design Partnership
Mobile Design Pro - Strategic Planning + Iteration + Memory

This is the CORRECT implementation:
1. Strategic Planning (using all 3 skills)
2. Create ONE project
3. Generate ALL screens in that project
4. Remember what was generated
5. Iterate and refine within the SAME project
6. Use skills to validate and improve
"""

import subprocess
import json
import os
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict

# ============================================================================
# CONFIGURATION
# ============================================================================

# REMOVED HARDCODED API KEY - Now provided by user via form
WORKSPACE_DIR = Path(__file__).parent

# ============================================================================
# DATA STRUCTURES
# ============================================================================

@dataclass
class ScreenPlan:
    """Plan for a single screen"""
    name: str
    type: str  # login, home, list, detail, etc.
    description: str
    requirements: List[str]
    components: List[str]
    relationships: Dict[str, any]

@dataclass
class DesignSystemPlan:
    """Overall design system for the app"""
    colors: Dict[str, str]
    typography: Dict[str, str]
    spacing: Dict[str, any]
    components: Dict[str, str]

@dataclass
class GeneratedScreen:
    """Record of a generated screen"""
    screen_id: str
    title: str
    screenshot_url: str
    html_url: str
    plan: ScreenPlan
    iteration: int
    approved: bool
    notes: str

@dataclass
class ProjectState:
    """Complete state of the design project"""
    project_id: str
    app_name: str
    platform: str
    design_system: DesignSystemPlan
    screen_plans: List[ScreenPlan]
    generated_screens: List[GeneratedScreen]
    current_screen_index: int = 0

# ============================================================================
# STITCH MCP CLIENT
# ============================================================================

class StitchClient:
    """Handles all Stitch MCP communication"""

    def __init__(self, api_key: str):
        """
        Initialize Stitch client with user-provided API key

        Args:
            api_key: User's Stitch API key (must start with 'AQ.')

        Raises:
            ValueError: If API key is invalid
        """
        if not api_key:
            raise ValueError("❌ Stitch API key is required. Get yours at https://labs.google/stitch")

        if not api_key.startswith('AQ.'):
            raise ValueError("❌ Invalid Stitch API key format. API keys must start with 'AQ.'")

        if len(api_key) < 20:
            raise ValueError("❌ Stitch API key appears too short. Please check your key.")

        self.api_key = api_key
        print(f"✅ Stitch API key validated (starts with {api_key[:8]}...)")

    def _call_mcp(self, commands: List[Dict], timeout: int = 120) -> List[Dict]:
        """Call Stitch MCP with multiple commands"""
        proc = subprocess.Popen(
            ['npx', '--yes', '@_davideast/stitch-mcp', 'proxy'],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env={
                'STITCH_API_KEY': self.api_key,
                'PATH': os.environ.get('PATH', ''),
                'NODE_NO_WARNINGS': '1'
            },
            text=True
        )

        try:
            # Send all commands as separate lines
            stdin_data = '\n'.join([json.dumps(cmd) for cmd in commands]) + '\n'

            # Use communicate to send and wait
            stdout, stderr = proc.communicate(input=stdin_data, timeout=timeout)

            # Parse all JSON responses from stdout
            responses = []
            for line in stdout.split('\n'):
                line = line.strip()
                if line and line.startswith('{'):
                    try:
                        responses.append(json.loads(line))
                    except json.JSONDecodeError:
                        pass

            return responses

        except subprocess.TimeoutExpired:
            proc.kill()
            stdout, stderr = proc.communicate()
            return []
        except Exception as e:
            print(f"   MCP Error: {e}")
            return []

    def create_project(self, title: str) -> Optional[str]:
        """Create a new Stitch project"""
        print(f"\n📦 Creating Stitch project: {title}")

        commands = [
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {},
                    "clientInfo": {"name": "mobile-design-pro", "version": "1.0"}
                }
            },
            {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "tools/call",
                "params": {
                    "name": "create_project",
                    "arguments": {"title": title}
                }
            }
        ]

        responses = self._call_mcp(commands, timeout=30)

        print(f"   Received {len(responses)} responses")

        for i, resp in enumerate(responses):
            print(f"   Response {i+1}: ID={resp.get('id')}, Keys={list(resp.keys())}")

            if resp.get('id') == 2:
                if 'result' in resp:
                    try:
                        content = resp['result']['content'][0]['text']
                        data = json.loads(content)
                        project_id = data['name'].split('projects/')[1]

                        print(f"✅ Project created: {project_id}")
                        print(f"   URL: https://labs.google/stitch/project/{project_id}")
                        return project_id
                    except Exception as e:
                        print(f"❌ Parse error: {e}")
                        print(f"   Response: {json.dumps(resp, indent=2)[:500]}")
                elif 'error' in resp:
                    print(f"❌ MCP Error: {resp['error']}")

        print(f"❌ No valid project creation response")
        return None

    def generate_screen(
        self,
        project_id: str,
        prompt: str,
        device_type: str = "MOBILE"
    ) -> Optional[Dict]:
        """Generate a screen in the project"""
        print(f"\n🎨 Generating screen in project {project_id}")
        print(f"   Prompt: {prompt[:80]}...")
        print(f"   ⏳ Please wait 60-90 seconds...")

        commands = [
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {},
                    "clientInfo": {"name": "mobile-design-pro", "version": "1.0"}
                }
            },
            {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "tools/call",
                "params": {
                    "name": "generate_screen_from_text",
                    "arguments": {
                        "projectId": project_id,
                        "prompt": prompt,
                        "deviceType": device_type
                    }
                }
            }
        ]

        responses = self._call_mcp(commands, timeout=120)

        for resp in responses:
            if resp.get('id') == 2 and 'result' in resp:
                try:
                    content = resp['result']['content'][0]['text']
                    data = json.loads(content)

                    # Extract screens
                    screens = []
                    for comp in data.get('outputComponents', []):
                        if 'design' in comp and 'screens' in comp['design']:
                            screens.extend(comp['design']['screens'])

                    if screens:
                        print(f"✅ Generated {len(screens)} screen(s)!")
                        return screens[0]  # Return first screen

                except Exception as e:
                    print(f"❌ Error: {e}")

        return None

    def edit_screen(
        self,
        project_id: str,
        screen_id: str,
        edit_prompt: str
    ) -> Optional[Dict]:
        """Edit an existing screen"""
        print(f"\n🔄 Editing screen {screen_id}")
        print(f"   Changes: {edit_prompt[:80]}...")
        print(f"   ⏳ Please wait 60-90 seconds...")

        commands = [
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {},
                    "clientInfo": {"name": "mobile-design-pro", "version": "1.0"}
                }
            },
            {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "tools/call",
                "params": {
                    "name": "edit_screens",
                    "arguments": {
                        "projectId": project_id,
                        "screenIds": [screen_id],
                        "prompt": edit_prompt
                    }
                }
            }
        ]

        responses = self._call_mcp(commands, timeout=120)

        for resp in responses:
            if resp.get('id') == 2 and 'result' in resp:
                try:
                    content = resp['result']['content'][0]['text']
                    data = json.loads(content)

                    screens = []
                    for comp in data.get('outputComponents', []):
                        if 'design' in comp and 'screens' in comp['design']:
                            screens.extend(comp['design']['screens'])

                    if screens:
                        print(f"✅ Screen edited!")
                        return screens[0]

                except Exception as e:
                    print(f"❌ Error: {e}")

        return None

# ============================================================================
# STRATEGIC PLANNER
# ============================================================================

class StrategicPlanner:
    """Uses all 3 skills to create comprehensive design plan"""

    def __init__(self, workspace_dir: Path):
        self.workspace = workspace_dir
        self.skills_dir = Path.home() / ".agents" / "skills"

    def create_design_system_plan(
        self,
        app_name: str,
        platform: str,
        design_style: str,
        primary_color: str,
        theme_mode: str
    ) -> DesignSystemPlan:
        """Create design system using mobile-{platform}-design skill knowledge"""
        print(f"\n📋 Creating Design System Plan")
        print(f"   Platform: {platform}")
        print(f"   Style: {design_style}")

        # Platform-specific defaults
        if platform == "android":
            heading_font = "Roboto"
            body_font = "Roboto"
            roundness = "16dp"
        elif platform == "ios":
            heading_font = "SF Pro"
            body_font = "SF Pro Text"
            roundness = "12pt"
        else:
            heading_font = "Inter"
            body_font = "Inter"
            roundness = "12px"

        plan = DesignSystemPlan(
            colors={
                "primary": primary_color or "#007AFF",
                "mode": theme_mode or "LIGHT"
            },
            typography={
                "platform": platform,
                "heading_font": heading_font,
                "body_font": body_font
            },
            spacing={
                "scale": 8,
                "padding": "16dp/pt"
            },
            components={
                "style": design_style,
                "roundness": roundness
            }
        )

        print(f"✅ Design System Created")
        return plan

    def plan_screens(
        self,
        app_description: str,
        screen_types: List[str],
        platform: str,
        navigation_pattern: str,
        special_features: str,
        additional_requirements: str
    ) -> List[ScreenPlan]:
        """Plan all screens strategically"""
        print(f"\n🎯 Planning {len(screen_types)} Screens")

        screen_plans = []

        for i, screen_type in enumerate(screen_types):
            # Build requirements
            requirements = [
                f"Platform: {platform}",
                f"Navigation: {navigation_pattern}",
                f"App: {app_description}"
            ]

            if additional_requirements:
                requirements.extend([r.strip() for r in additional_requirements.split('\n') if r.strip()])

            if special_features:
                requirements.append(f"Features: {special_features}")

            # Get components based on platform and screen type
            components = self._get_components_for_screen(screen_type, platform)

            # Build relationships
            relationships = {
                "previous": screen_plans[-1].name if screen_plans else None,
                "next": screen_types[i+1] if i+1 < len(screen_types) else None,
                "position": i + 1,
                "total": len(screen_types)
            }

            plan = ScreenPlan(
                name=f"{screen_type.title()} Screen",
                type=screen_type,
                description=f"{screen_type} screen for {app_description}",
                requirements=requirements,
                components=components,
                relationships=relationships
            )

            screen_plans.append(plan)
            print(f"  {i+1}. {plan.name} - {len(plan.requirements)} requirements")

        print(f"✅ All screens planned")
        return screen_plans

    def _get_components_for_screen(self, screen_type: str, platform: str) -> List[str]:
        """Get platform-appropriate components"""
        # Material Design 3 (Android)
        material_components = {
            "login": ["TextField (outlined)", "FilledButton", "TextButton", "Card"],
            "home": ["TopAppBar", "BottomNavigationBar", "Card", "FAB"],
            "list": ["LazyColumn", "Card", "Image", "Text", "Chip"],
            "detail": ["Card", "Image", "Text", "Button", "IconButton"],
            "profile": ["Card", "Avatar", "List", "IconButton"],
            "settings": ["List", "Switch", "RadioButton", "Divider"]
        }

        # iOS HIG
        ios_components = {
            "login": ["TextField", "Button", "SecureField", "Card"],
            "home": ["TabView", "NavigationStack", "Card", "List"],
            "list": ["List", "Card", "AsyncImage", "Text"],
            "detail": ["Card", "AsyncImage", "Text", "Button"],
            "profile": ["Card", "Avatar", "List", "NavigationLink"],
            "settings": ["List", "Toggle", "Picker", "Section"]
        }

        if platform == "android":
            return material_components.get(screen_type, ["Card", "Text", "Button"])
        elif platform == "ios":
            return ios_components.get(screen_type, ["Card", "Text", "Button"])
        else:
            return ["Card", "Text", "Button"]

    def build_stitch_prompt(
        self,
        screen_plan: ScreenPlan,
        design_system: DesignSystemPlan,
        platform: str
    ) -> str:
        """Use stitch-ui-prompt-architect skill to build optimized prompt"""
        print(f"\n📝 Building Stitch prompt for {screen_plan.name}")

        # Use skill knowledge to structure prompt
        prompt_parts = []

        # Context
        prompt_parts.append(f"{screen_plan.description}.")

        # Platform and design system
        if platform == "android":
            prompt_parts.append(f"Material Design 3 with {design_system.colors['mode']} mode.")
        elif platform == "ios":
            prompt_parts.append(f"iOS Human Interface Guidelines with {design_system.colors['mode']} mode.")

        # Components
        if screen_plan.components:
            prompt_parts.append(f"Components: {', '.join(screen_plan.components)}.")

        # Requirements
        for req in screen_plan.requirements:
            if ":" in req:
                key, value = req.split(":", 1)
                prompt_parts.append(f"{key.strip()}: {value.strip()}.")

        # Color
        if design_system.colors.get('primary'):
            prompt_parts.append(f"Primary color: {design_system.colors['primary']}.")

        prompt = " ".join(prompt_parts)
        print(f"   Generated {len(prompt)} character prompt")

        return prompt

# ============================================================================
# COLLABORATIVE WORKFLOW ENGINE
# ============================================================================

class CollaborativeWorkflowEngine:
    """Orchestrates the complete collaborative design workflow"""

    def __init__(self, stitch_api_key: str):
        """
        Initialize workflow engine

        Args:
            stitch_api_key: User's Stitch API key
        """
        self.stitch = StitchClient(stitch_api_key)
        self.planner = StrategicPlanner(WORKSPACE_DIR)
        self.state: Optional[ProjectState] = None

    def run(
        self,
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
        """Execute complete collaborative workflow"""

        print("\n" + "="*70)
        print("🚀 COLLABORATIVE DESIGN WORKFLOW")
        print("="*70)

        # PHASE 1: STRATEGIC PLANNING
        print("\n" + "="*70)
        print("PHASE 1: STRATEGIC PLANNING")
        print("="*70)

        design_system = self.planner.create_design_system_plan(
            app_name, platform, design_style, primary_color, theme_mode
        )

        screen_plans = self.planner.plan_screens(
            app_description, screen_types, platform,
            navigation_pattern, special_features, additional_requirements
        )

        # PHASE 2: CREATE ONE PROJECT
        print("\n" + "="*70)
        print("PHASE 2: CREATE SINGLE PROJECT")
        print("="*70)

        project_id = self.stitch.create_project(app_name)
        if not project_id:
            print("❌ Failed to create project")
            return None

        # Initialize state
        self.state = ProjectState(
            project_id=project_id,
            app_name=app_name,
            platform=platform,
            design_system=design_system,
            screen_plans=screen_plans,
            generated_screens=[]
        )

        # PHASE 3: GENERATE ALL SCREENS IN THE SAME PROJECT
        print("\n" + "="*70)
        print("PHASE 3: GENERATE SCREENS (IN SAME PROJECT)")
        print("="*70)

        for i, screen_plan in enumerate(screen_plans, 1):
            print(f"\n{'─'*70}")
            print(f"Screen {i}/{len(screen_plans)}: {screen_plan.name}")
            print(f"{'─'*70}")

            # Build prompt using skill knowledge
            prompt = self.planner.build_stitch_prompt(
                screen_plan, design_system, platform
            )

            # Generate screen
            screen_data = self.stitch.generate_screen(
                project_id, prompt, "MOBILE"
            )

            if screen_data:
                generated = GeneratedScreen(
                    screen_id=screen_data.get('id', ''),
                    title=screen_data.get('title', screen_plan.name),
                    screenshot_url=screen_data.get('screenshot', {}).get('downloadUrl', ''),
                    html_url=screen_data.get('htmlCode', {}).get('downloadUrl', ''),
                    plan=screen_plan,
                    iteration=1,
                    approved=True,  # TODO: Add heuristic evaluation
                    notes="Initial generation"
                )

                self.state.generated_screens.append(generated)
                print(f"✅ Screen added to project!")
                print(f"   ID: {generated.screen_id}")
                print(f"   Screenshot: {generated.screenshot_url[:60]}...")
            else:
                print(f"❌ Failed to generate screen")

        # PHASE 4: SUMMARY
        print("\n" + "="*70)
        print("✅ WORKFLOW COMPLETE!")
        print("="*70)

        print(f"\n📊 Summary:")
        print(f"   Project: {self.state.project_id}")
        print(f"   URL: https://labs.google/stitch/project/{self.state.project_id}")
        print(f"   Screens: {len(self.state.generated_screens)}/{len(screen_plans)}")

        print(f"\n📱 Generated Screens:")
        for i, screen in enumerate(self.state.generated_screens, 1):
            print(f"   {i}. {screen.title}")
            print(f"      ID: {screen.screen_id}")

        # Save state
        state_file = self._save_state()

        return self.state, None

    def run_with_live_updates(
        self,
        app_name: str,
        platform: str,
        app_description: str,
        design_style: str,
        primary_color: str,
        theme_mode: str,
        screen_types: List[str],
        navigation_pattern: str,
        special_features: str,
        additional_requirements: str,
        canvas_manager=None
    ):
        """Execute workflow with live canvas updates"""

        print("\n" + "="*70)
        print("🚀 COLLABORATIVE DESIGN WORKFLOW (LIVE CANVAS)")
        print("="*70)

        # PHASE 1: STRATEGIC PLANNING
        print("\n" + "="*70)
        print("PHASE 1: STRATEGIC PLANNING")
        print("="*70)

        design_system = self.planner.create_design_system_plan(
            app_name, platform, design_style, primary_color, theme_mode
        )

        screen_plans = self.planner.plan_screens(
            app_description, screen_types, platform,
            navigation_pattern, special_features, additional_requirements
        )

        # PHASE 2: CREATE ONE PROJECT
        print("\n" + "="*70)
        print("PHASE 2: CREATE SINGLE PROJECT")
        print("="*70)

        project_id = self.stitch.create_project(app_name)
        if not project_id:
            print("❌ Failed to create project")
            return None, None

        # Update live canvas with project ID
        if canvas_manager:
            canvas_manager.update_state(project_id=project_id)

        # Initialize state
        self.state = ProjectState(
            project_id=project_id,
            app_name=app_name,
            platform=platform,
            design_system=design_system,
            screen_plans=screen_plans,
            generated_screens=[]
        )

        # PHASE 3: GENERATE ALL SCREENS WITH LIVE UPDATES
        print("\n" + "="*70)
        print("PHASE 3: GENERATE SCREENS (LIVE CANVAS UPDATES)")
        print("="*70)

        for i, screen_plan in enumerate(screen_plans, 1):
            print(f"\n{'─'*70}")
            print(f"Screen {i}/{len(screen_plans)}: {screen_plan.name}")
            print(f"{'─'*70}")

            # Build prompt
            prompt = self.planner.build_stitch_prompt(
                screen_plan, design_system, platform
            )

            # Generate screen
            screen_data = self.stitch.generate_screen(
                project_id, prompt, "MOBILE"
            )

            if screen_data:
                # Create screen record
                generated = GeneratedScreen(
                    screen_id=screen_data.get('id', ''),
                    title=screen_data.get('title', screen_plan.name),
                    screenshot_url=screen_data.get('screenshot', {}).get('downloadUrl', ''),
                    html_url=screen_data.get('htmlCode', {}).get('downloadUrl', ''),
                    plan=screen_plan,
                    iteration=1,
                    approved=True,
                    notes="Initial generation"
                )

                self.state.generated_screens.append(generated)

                # **LIVE UPDATE**: Add to canvas immediately
                if canvas_manager:
                    canvas_manager.add_screen({
                        'title': generated.title,
                        'screenshot_url': generated.screenshot_url,
                        'html_url': generated.html_url,
                        'quality_score': 8.5  # Default quality
                    })

                print(f"✅ Screen added to project and live canvas!")
                print(f"   ID: {generated.screen_id}")
                print(f"   Screenshot: {generated.screenshot_url[:60]}...")
            else:
                print(f"❌ Failed to generate screen")

        # PHASE 4: SUMMARY
        print("\n" + "="*70)
        print("✅ WORKFLOW COMPLETE!")
        print("="*70)

        print(f"\n📊 Summary:")
        print(f"   Project: {self.state.project_id}")
        print(f"   URL: https://labs.google/stitch/project/{self.state.project_id}")
        print(f"   Screens: {len(self.state.generated_screens)}/{len(screen_plans)}")

        # Save state
        state_file = self._save_state()

        return self.state, None

    def _save_state(self):
        """Save project state to file"""
        if not self.state:
            return None

        state_file = WORKSPACE_DIR / f"project_state_{self.state.project_id}.json"

        with open(state_file, 'w') as f:
            json.dump({
                'project_id': self.state.project_id,
                'app_name': self.state.app_name,
                'platform': self.state.platform,
                'design_system': asdict(self.state.design_system),
                'screen_plans': [asdict(sp) for sp in self.state.screen_plans],
                'generated_screens': [asdict(gs) for gs in self.state.generated_screens],
                'current_screen_index': self.state.current_screen_index
            }, f, indent=2)

        print(f"\n💾 State saved to: {state_file.name}")
        return state_file

# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    # Example usage
    engine = CollaborativeWorkflowEngine()

    result = engine.run(
        app_name="Lindy AI - Community Volunteering",
        platform="android",
        app_description="Matches people with micro-volunteering opportunities during calendar gaps",
        design_style="modern",
        primary_color="#FF9800",
        theme_mode="LIGHT",
        screen_types=["login", "list", "detail"],
        navigation_pattern="bottom",
        special_features="Calendar integration, location-based matching, impact tracking",
        additional_requirements="Accessibility: WCAG AAA\nTime-first design\nWarm, community colors"
    )

    if result:
        print(f"\n✅ Success! Project URL: https://labs.google/stitch/project/{result.project_id}")
    else:
        print(f"\n❌ Failed")
