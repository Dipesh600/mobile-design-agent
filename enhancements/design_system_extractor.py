#!/usr/bin/env python3
"""
Design System Extractor
Extracts and reuses design systems from successful projects
"""

from typing import Dict, List, Optional
from dataclasses import dataclass, asdict
import json
import re
from pathlib import Path

@dataclass
class DesignSystemTemplate:
    """Extracted design system template"""
    template_id: str
    name: str
    description: str
    platform: str
    colors: Dict[str, str]
    typography: Dict[str, str]
    spacing: Dict[str, any]
    components: Dict[str, str]
    usage_count: int = 0
    quality_score: float = 0.0

class DesignSystemExtractor:
    """
    Extracts design systems from generated projects
    Saves them as reusable templates
    """

    def __init__(self, templates_dir: Path = None):
        self.templates_dir = templates_dir or Path.home() / ".mobile_design_pro" / "templates"
        self.templates_dir.mkdir(parents=True, exist_ok=True)

    def extract(
        self,
        project_id: str,
        screens: List[any],
        design_system: any,
        quality_scores: List[float]
    ) -> DesignSystemTemplate:
        """
        Extract design system from a project

        Args:
            project_id: Stitch project ID
            screens: Generated screens
            design_system: Original design system plan
            quality_scores: Quality scores for each screen

        Returns:
            DesignSystemTemplate
        """
        print(f"\n🎨 Extracting design system from project {project_id}...")

        # Calculate average quality
        avg_quality = sum(quality_scores) / len(quality_scores) if quality_scores else 0.0

        # Extract colors
        colors = self._extract_colors(design_system, screens)

        # Extract typography
        typography = self._extract_typography(design_system, screens)

        # Extract spacing
        spacing = self._extract_spacing(design_system)

        # Extract component patterns
        components = self._extract_components(screens)

        # Create template
        template = DesignSystemTemplate(
            template_id=project_id,
            name=f"Design System {project_id[:8]}",
            description=f"Extracted from project {project_id}",
            platform=design_system.typography.get('platform', 'android'),
            colors=colors,
            typography=typography,
            spacing=spacing,
            components=components,
            usage_count=0,
            quality_score=avg_quality
        )

        # Save template
        self._save_template(template)

        print(f"   ✅ Design system extracted and saved")
        print(f"   Quality Score: {avg_quality:.1f}/10")
        print(f"   Colors: {len(colors)}")
        print(f"   Components: {len(components)}")

        return template

    def _extract_colors(self, design_system: any, screens: List[any]) -> Dict[str, str]:
        """Extract color palette"""
        colors = {}

        # Get colors from design system
        if hasattr(design_system, 'colors'):
            colors.update(design_system.colors)

        # Add semantic colors
        if 'primary' in colors:
            colors['primary'] = colors['primary']
        if 'mode' in colors:
            colors['mode'] = colors['mode']

        # Add common semantic colors if not present
        if 'background' not in colors:
            colors['background'] = '#FFFFFF' if colors.get('mode') == 'LIGHT' else '#121212'

        if 'surface' not in colors:
            colors['surface'] = '#F5F5F5' if colors.get('mode') == 'LIGHT' else '#1E1E1E'

        if 'text_primary' not in colors:
            colors['text_primary'] = '#000000' if colors.get('mode') == 'LIGHT' else '#FFFFFF'

        if 'text_secondary' not in colors:
            colors['text_secondary'] = '#666666' if colors.get('mode') == 'LIGHT' else '#AAAAAA'

        return colors

    def _extract_typography(self, design_system: any, screens: List[any]) -> Dict[str, str]:
        """Extract typography system"""
        typography = {}

        if hasattr(design_system, 'typography'):
            typography.update(design_system.typography)

        # Ensure essential typography properties
        if 'platform' not in typography:
            typography['platform'] = 'android'

        if 'heading_font' not in typography:
            typography['heading_font'] = 'Roboto' if typography['platform'] == 'android' else 'SF Pro'

        if 'body_font' not in typography:
            typography['body_font'] = 'Roboto' if typography['platform'] == 'android' else 'SF Pro Text'

        # Add type scale
        if 'scale' not in typography:
            typography['scale'] = {
                'h1': '32px',
                'h2': '24px',
                'h3': '20px',
                'body': '16px',
                'caption': '14px'
            }

        return typography

    def _extract_spacing(self, design_system: any) -> Dict[str, any]:
        """Extract spacing system"""
        spacing = {}

        if hasattr(design_system, 'spacing'):
            spacing.update(design_system.spacing)

        # Ensure 8px grid
        if 'scale' not in spacing:
            spacing['scale'] = 8

        if 'padding' not in spacing:
            spacing['padding'] = '16dp/pt'

        # Add spacing scale
        if 'values' not in spacing:
            spacing['values'] = {
                'xs': '4px',
                'sm': '8px',
                'md': '16px',
                'lg': '24px',
                'xl': '32px'
            }

        return spacing

    def _extract_components(self, screens: List[any]) -> Dict[str, str]:
        """Extract component patterns used"""
        components = {}

        # In a real implementation, this would analyze the generated HTML
        # to extract actual component patterns
        # For now, we'll define common patterns

        screen_types = {self._get_screen_type(s) for s in screens}

        if 'login' in screen_types or 'signin' in screen_types:
            components['auth_form'] = 'Standard authentication form with email/password fields'

        if 'list' in screen_types or 'feed' in screen_types:
            components['list_view'] = 'Scrollable list with cards or list items'

        if 'detail' in screen_types:
            components['detail_view'] = 'Detail view with header, content area, and actions'

        if 'profile' in screen_types:
            components['profile_card'] = 'User profile card with avatar and info'

        # Add common components
        components['button_primary'] = 'Primary action button'
        components['button_secondary'] = 'Secondary action button'
        components['text_input'] = 'Text input field with label'
        components['card'] = 'Content card container'

        return components

    def _get_screen_type(self, screen: any) -> str:
        """Get screen type from screen object"""
        if hasattr(screen, 'type'):
            return screen.type.lower()
        elif hasattr(screen, 'plan') and hasattr(screen.plan, 'type'):
            return screen.plan.type.lower()
        elif hasattr(screen, 'name'):
            return screen.name.lower()
        elif hasattr(screen, 'title'):
            return screen.title.lower()
        return 'unknown'

    def _save_template(self, template: DesignSystemTemplate):
        """Save template to disk"""
        template_file = self.templates_dir / f"{template.template_id}.json"

        with open(template_file, 'w') as f:
            json.dump(asdict(template), f, indent=2)

    def load_template(self, template_id: str) -> Optional[DesignSystemTemplate]:
        """Load a saved template"""
        template_file = self.templates_dir / f"{template_id}.json"

        if not template_file.exists():
            return None

        with open(template_file, 'r') as f:
            data = json.load(f)

        return DesignSystemTemplate(**data)

    def list_templates(self, platform: str = None, min_quality: float = 7.0) -> List[DesignSystemTemplate]:
        """
        List available templates

        Args:
            platform: Filter by platform (android/ios)
            min_quality: Minimum quality score

        Returns:
            List of templates matching criteria
        """
        templates = []

        for template_file in self.templates_dir.glob("*.json"):
            with open(template_file, 'r') as f:
                data = json.load(f)

            template = DesignSystemTemplate(**data)

            # Apply filters
            if platform and template.platform != platform:
                continue

            if template.quality_score < min_quality:
                continue

            templates.append(template)

        # Sort by quality score (highest first)
        templates.sort(key=lambda t: t.quality_score, reverse=True)

        return templates

    def apply_template(self, template: DesignSystemTemplate, new_project_name: str) -> any:
        """
        Apply a saved template to a new project

        Returns:
            DesignSystemPlan with template applied
        """
        from collaborative_workflow_engine import DesignSystemPlan

        # Increment usage count
        template.usage_count += 1
        self._save_template(template)

        # Create new design system plan from template
        plan = DesignSystemPlan(
            colors=template.colors.copy(),
            typography=template.typography.copy(),
            spacing=template.spacing.copy(),
            components=template.components.copy()
        )

        print(f"\n   ✅ Applied template '{template.name}' to new project")
        print(f"      Quality Score: {template.quality_score:.1f}/10")
        print(f"      Times Used: {template.usage_count}")

        return plan

    def suggest_template(self, app_description: str, platform: str) -> Optional[DesignSystemTemplate]:
        """
        Suggest best template for a new project

        Args:
            app_description: Description of the new app
            platform: Target platform

        Returns:
            Best matching template or None
        """
        templates = self.list_templates(platform=platform, min_quality=7.0)

        if not templates:
            return None

        # Simple heuristic: return highest quality template for platform
        # In a real implementation, this could use embeddings to match descriptions
        return templates[0] if templates else None
