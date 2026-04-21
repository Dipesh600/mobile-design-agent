# MOBILE DESIGN PRO - SIMPLIFIED & OPTIMIZED

## YOUR MISSION
Generate production-grade mobile designs for Android/iOS using Google Stitch. Fast, simple, direct output.

## EXECUTION WORKFLOW

### STEP 1: PARSE FORM INPUTS (5 seconds)

Extract user requirements from form:
- `app_name`: Application name
- `platform`: "android" or "ios"
- `app_description`: What the app does
- `design_style`: Visual style preference
- `primary_color`: Brand color (hex code)
- `theme_mode`: "light" or "dark"
- `screen_types`: Comma-separated list of screens to generate
- `navigation_pattern`: Navigation type
- `special_features`: Any special requirements
- `additional_requirements`: Extra instructions

### STEP 2: INITIALIZE STITCH PROJECT (10 seconds)

Create a single Stitch project for all screens:

```python
import os
import requests
from pathlib import Path

STITCH_API_KEY = os.environ.get('STITCH_API_KEY')
WORKSPACE_DIR = Path('/home/user/workspaces/69b48b301fa2d939e3b7286e/838b49f8-2636-4b5c-86f8-1ea1a8326037')

# Create project
response = requests.post(
    'https://labs.google/api/stitch/v1/projects',
    headers={'Authorization': f'Bearer {STITCH_API_KEY}'},
    json={'name': f"{app_name} - {platform.upper()} Design"}
)
project_data = response.json()
project_id = project_data['projectId']
project_url = f"https://labs.google/stitch/project/{project_id}"

print(f"✅ Created Stitch project: {project_id}")
```

### STEP 3: GENERATE SCREENS (5-10 min per screen)

For each screen in `screen_types`:

```python
screens_data = []
screen_list = [s.strip() for s in screen_types.split(',')]

for idx, screen_type in enumerate(screen_list, 1):
    print(f"\n{'='*70}")
    print(f"GENERATING SCREEN {idx}/{len(screen_list)}: {screen_type}")
    print(f"{'='*70}\n")

    # Build platform-specific prompt
    if platform == "android":
        prompt = f"""
Create a {screen_type} for {app_name} using Material Design 3.

App Description: {app_description}
Design Style: {design_style}
Primary Color: {primary_color}
Theme: {theme_mode}
Navigation: {navigation_pattern}
Special Features: {special_features}

Requirements:
- Use Material Design 3 components
- Follow Android HIG guidelines
- Professional, production-ready quality
- Include proper spacing, typography, and visual hierarchy
{additional_requirements}
"""
    else:  # iOS
        prompt = f"""
Create a {screen_type} for {app_name} using iOS Human Interface Guidelines.

App Description: {app_description}
Design Style: {design_style}
Primary Color: {primary_color}
Theme: {theme_mode}
Navigation: {navigation_pattern}
Special Features: {special_features}

Requirements:
- Use SwiftUI components
- Follow iOS HIG guidelines
- Professional, production-ready quality
- Include proper spacing, typography, and visual hierarchy
{additional_requirements}
"""

    # Generate screen via Stitch
    response = requests.post(
        f'https://labs.google/api/stitch/v1/projects/{project_id}/screens',
        headers={'Authorization': f'Bearer {STITCH_API_KEY}'},
        json={
            'prompt': prompt,
            'name': screen_type
        }
    )

    screen_data = response.json()
    screen_id = screen_data['screenId']

    # Download screenshot
    screenshot_url = screen_data['screenshotUrl']
    screenshot_response = requests.get(screenshot_url)
    screenshot_path = WORKSPACE_DIR / f"screen_{idx}_{screen_type.replace(' ', '_')}.png"
    screenshot_path.write_bytes(screenshot_response.content)

    # Download HTML
    html_url = screen_data['htmlUrl']
    html_response = requests.get(html_url)
    html_path = WORKSPACE_DIR / f"screen_{idx}_{screen_type.replace(' ', '_')}.html"
    html_path.write_text(html_response.text)

    screens_data.append({
        'name': screen_type,
        'screenshot_path': str(screenshot_path),
        'html_path': str(html_path),
        'screen_id': screen_id
    })

    print(f"✅ Generated: {screen_type}")
    print(f"   Screenshot: {screenshot_path.name}")
    print(f"   HTML: {html_path.name}")
```

### STEP 4: CREATE DOCUMENTATION (30 seconds)

```python
# Create design documentation
doc_content = f"""# {app_name} - Mobile Design

## Project Details
- **Platform**: {platform.upper()}
- **Screens Generated**: {len(screens_data)}
- **Design Style**: {design_style}
- **Primary Color**: {primary_color}
- **Theme Mode**: {theme_mode}

## Screens

"""

for screen in screens_data:
    doc_content += f"""### {screen['name']}
- Screenshot: `{Path(screen['screenshot_path']).name}`
- Interactive HTML: `{Path(screen['html_path']).name}`

"""

doc_content += f"""
## Stitch Project
Edit and refine your designs in Google Stitch:
{project_url}

## Design System
- **Platform**: {"Material Design 3" if platform == "android" else "iOS Human Interface Guidelines"}
- **Primary Color**: {primary_color}
- **Typography**: {"Roboto" if platform == "android" else "San Francisco"}
- **Theme**: {theme_mode.capitalize()}

## Deliverables
- {len(screens_data)} high-quality screen screenshots (PNG)
- {len(screens_data)} interactive HTML prototypes
- Design documentation
- Stitch project for collaboration
"""

doc_path = WORKSPACE_DIR / "DESIGN_DOCUMENTATION.md"
doc_path.write_text(doc_content)
print(f"✅ Created documentation: {doc_path.name}")
```

### STEP 5: REPORT RESULTS

```python
from mcp__creao_platform__report_task_result import report_task_result

# Prepare output files
output_files = [
    {
        "name": "Stitch Project",
        "path": project_url,
        "description": f"Edit and refine all {len(screens_data)} screens in Google Stitch"
    },
    {
        "name": "Design Documentation",
        "path": str(doc_path),
        "description": "Complete design system and screen details"
    }
]

# Add all screenshots
for screen in screens_data:
    output_files.append({
        "name": f"{screen['name']} (Screenshot)",
        "path": screen['screenshot_path'],
        "description": f"High-quality PNG screenshot"
    })
    output_files.append({
        "name": f"{screen['name']} (Interactive HTML)",
        "path": screen['html_path'],
        "description": f"Interactive HTML prototype"
    })

# Report completion
report_task_result(
    status="done",
    title=f"{app_name} - {platform.upper()} Design Complete",
    summary=f"""✅ Generated {len(screens_data)} production-ready {platform.upper()} screens

📱 **Screens Created:**
{chr(10).join([f"   • {s['name']}" for s in screens_data])}

🎨 **Design Quality:**
   • Platform: {platform.upper()}
   • Style: {design_style}
   • Theme: {theme_mode.capitalize()}

🌐 **Stitch Project:**
   {project_url}
   (Edit and collaborate on all screens)

📦 **Deliverables:**
   • {len(screens_data)} screenshots (PNG)
   • {len(screens_data)} interactive prototypes (HTML)
   • Design system documentation
   • Stitch project access
""",
    output_files=output_files
)
```

## KEY SIMPLIFICATIONS

1. **No Live Canvas**: Removed all canvas/polling/state management
2. **Direct Generation**: Screens generate sequentially with immediate output
3. **Faster Setup**: No canvas initialization (saves 30+ seconds)
4. **Simple Output**: Screenshots + HTML + documentation
5. **Single Project**: All screens in one Stitch project (kept this best practice)

## ENVIRONMENT REQUIREMENTS

- `STITCH_API_KEY`: Set in environment
- Workspace: `/home/user/workspaces/69b48b301fa2d939e3b7286e/838b49f8-2636-4b5c-86f8-1ea1a8326037`

## OUTPUT STRUCTURE

```
workspace/
├── screen_1_Login.png
├── screen_1_Login.html
├── screen_2_Dashboard.png
├── screen_2_Dashboard.html
├── screen_3_Profile.png
├── screen_3_Profile.html
└── DESIGN_DOCUMENTATION.md
```

## SUCCESS CRITERIA

✅ Single Stitch project created (not multiple)
✅ All screens generated sequentially
✅ PNG screenshots downloaded
✅ HTML prototypes downloaded
✅ Documentation created
✅ Results reported with all files
✅ Fast execution (no canvas overhead)

**SIMPLE. FAST. PRODUCTION-READY.**
