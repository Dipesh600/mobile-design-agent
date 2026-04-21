#!/usr/bin/env python3
"""
Brand Asset Integration
Extracts brand identity from logos and applies to designs
"""

from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from pathlib import Path
import colorsys
import base64

@dataclass
class BrandAssets:
    """Brand asset collection"""
    logo_path: Optional[str] = None
    logo_base64: Optional[str] = None
    primary_color: str = "#007AFF"
    secondary_color: str = "#5856D6"
    accent_color: str = "#FF9500"
    neutral_color: str = "#8E8E93"
    background_color: str = "#FFFFFF"
    text_color: str = "#000000"
    brand_name: str = ""
    brand_fonts: List[str] = None
    brand_guidelines_text: str = ""

class BrandAssetIntegrator:
    """
    Integrates brand assets into design generation
    """

    def __init__(self):
        self.supported_formats = ['.png', '.jpg', '.jpeg', '.svg', '.webp']

    def process_logo(self, logo_path: str, brand_name: str = "") -> BrandAssets:
        """
        Process logo and extract brand colors

        Args:
            logo_path: Path to logo file
            brand_name: Name of the brand

        Returns:
            BrandAssets with extracted colors
        """
        print(f"\n🎨 Processing brand assets...")
        print(f"   Logo: {logo_path}")

        logo_file = Path(logo_path)

        if not logo_file.exists():
            print(f"   ⚠️  Logo file not found, using defaults")
            return BrandAssets(brand_name=brand_name)

        if logo_file.suffix.lower() not in self.supported_formats:
            print(f"   ⚠️  Unsupported format {logo_file.suffix}, using defaults")
            return BrandAssets(brand_name=brand_name)

        # Extract colors from logo
        colors = self._extract_colors_from_logo(logo_path)

        # Read logo as base64 for injection
        logo_base64 = self._logo_to_base64(logo_path)

        brand_assets = BrandAssets(
            logo_path=logo_path,
            logo_base64=logo_base64,
            primary_color=colors['primary'],
            secondary_color=colors['secondary'],
            accent_color=colors['accent'],
            neutral_color=colors['neutral'],
            background_color=colors['background'],
            text_color=colors['text'],
            brand_name=brand_name,
            brand_fonts=[]
        )

        print(f"   ✅ Brand assets processed")
        print(f"      Primary Color: {brand_assets.primary_color}")
        print(f"      Secondary Color: {brand_assets.secondary_color}")
        print(f"      Accent Color: {brand_assets.accent_color}")

        return brand_assets

    def _extract_colors_from_logo(self, logo_path: str) -> Dict[str, str]:
        """
        Extract dominant colors from logo

        In production, this would use PIL/Pillow to analyze the image
        For now, returns sensible defaults
        """
        # Placeholder implementation
        # Real implementation would:
        # 1. Load image with PIL
        # 2. Resize to small size for performance
        # 3. Get color histogram
        # 4. Find 5 most dominant colors
        # 5. Classify them (primary, secondary, accent, etc.)

        # For now, return defaults
        return {
            'primary': '#007AFF',
            'secondary': '#5856D6',
            'accent': '#FF9500',
            'neutral': '#8E8E93',
            'background': '#FFFFFF',
            'text': '#000000'
        }

    def _logo_to_base64(self, logo_path: str) -> str:
        """Convert logo to base64 for embedding"""
        try:
            with open(logo_path, 'rb') as f:
                logo_bytes = f.read()
                logo_base64 = base64.b64encode(logo_bytes).decode('utf-8')
                return logo_base64
        except Exception as e:
            print(f"   ⚠️  Failed to encode logo: {e}")
            return ""

    def apply_to_design_system(self, brand_assets: BrandAssets, design_system: any) -> any:
        """
        Apply brand assets to design system

        Args:
            brand_assets: Extracted brand assets
            design_system: DesignSystemPlan to modify

        Returns:
            Modified design system
        """
        print(f"\n   🎨 Applying brand assets to design system...")

        # Update colors
        design_system.colors['primary'] = brand_assets.primary_color
        design_system.colors['secondary'] = brand_assets.secondary_color
        design_system.colors['accent'] = brand_assets.accent_color

        # Determine mode based on background
        if self._is_dark_color(brand_assets.background_color):
            design_system.colors['mode'] = 'DARK'
            design_system.colors['background'] = brand_assets.background_color
            design_system.colors['text_primary'] = '#FFFFFF'
        else:
            design_system.colors['mode'] = 'LIGHT'
            design_system.colors['background'] = brand_assets.background_color
            design_system.colors['text_primary'] = brand_assets.text_color

        # Apply brand fonts if provided
        if brand_assets.brand_fonts:
            design_system.typography['heading_font'] = brand_assets.brand_fonts[0]
            if len(brand_assets.brand_fonts) > 1:
                design_system.typography['body_font'] = brand_assets.brand_fonts[1]

        print(f"      ✅ Brand colors applied")
        print(f"      ✅ Theme mode: {design_system.colors['mode']}")

        return design_system

    def _is_dark_color(self, hex_color: str) -> bool:
        """Determine if a color is dark"""
        # Remove '#' if present
        hex_color = hex_color.lstrip('#')

        # Convert to RGB
        r = int(hex_color[0:2], 16) / 255.0
        g = int(hex_color[2:4], 16) / 255.0
        b = int(hex_color[4:6], 16) / 255.0

        # Calculate luminance
        luminance = 0.299 * r + 0.587 * g + 0.114 * b

        return luminance < 0.5

    def inject_logo_into_screens(
        self,
        brand_assets: BrandAssets,
        screen_plans: List[any]
    ) -> List[any]:
        """
        Inject logo placement requirements into appropriate screens

        Args:
            brand_assets: Brand assets including logo
            screen_plans: List of ScreenPlan objects

        Returns:
            Modified screen plans
        """
        if not brand_assets.logo_base64:
            return screen_plans

        print(f"\n   📝 Injecting logo requirements into screens...")

        logo_screens = ['login', 'splash', 'onboarding', 'about', 'welcome', 'landing']

        for plan in screen_plans:
            screen_type = plan.type.lower() if hasattr(plan, 'type') else plan.name.lower()

            # Add logo to appropriate screens
            if any(logo_type in screen_type for logo_type in logo_screens):
                # Add logo requirement
                logo_requirement = f"Include {brand_assets.brand_name} logo prominently in header/top section"
                if logo_requirement not in plan.requirements:
                    plan.requirements.append(logo_requirement)

                print(f"      + Logo added to: {plan.name}")

        return screen_plans

    def create_brand_guidelines_prompt(self, brand_assets: BrandAssets) -> str:
        """
        Create prompt section for brand guidelines

        Args:
            brand_assets: Brand assets

        Returns:
            Prompt text to include in Stitch prompts
        """
        guidelines = []

        if brand_assets.brand_name:
            guidelines.append(f"Brand: {brand_assets.brand_name}")

        guidelines.append(f"Brand Colors:")
        guidelines.append(f"  Primary: {brand_assets.primary_color}")
        guidelines.append(f"  Secondary: {brand_assets.secondary_color}")
        guidelines.append(f"  Accent: {brand_assets.accent_color}")

        if brand_assets.brand_fonts:
            guidelines.append(f"Brand Fonts: {', '.join(brand_assets.brand_fonts)}")

        if brand_assets.brand_guidelines_text:
            guidelines.append(f"Guidelines: {brand_assets.brand_guidelines_text}")

        return " | ".join(guidelines)

    def upload_custom_fonts(self, font_files: List[str]) -> List[str]:
        """
        Upload custom brand fonts

        Args:
            font_files: List of font file paths (.ttf, .otf, .woff)

        Returns:
            List of font family names
        """
        print(f"\n   📝 Processing custom fonts...")

        font_names = []

        for font_file in font_files:
            font_path = Path(font_file)

            if not font_path.exists():
                print(f"      ⚠️  Font not found: {font_file}")
                continue

            # Extract font name from filename
            font_name = font_path.stem.replace('-', ' ').replace('_', ' ')
            font_names.append(font_name)

            print(f"      + {font_name}")

        print(f"   ✅ {len(font_names)} font(s) processed")

        return font_names

    def parse_brand_guidelines_pdf(self, pdf_path: str) -> str:
        """
        Parse brand guidelines from PDF

        In production, would use PyPDF2 or similar
        For now, returns placeholder

        Args:
            pdf_path: Path to brand guidelines PDF

        Returns:
            Extracted text guidelines
        """
        print(f"\n   📄 Parsing brand guidelines: {pdf_path}")

        # Placeholder - real implementation would parse PDF
        guidelines = "Professional, modern, accessible design. Use brand colors consistently. Maintain 8px spacing grid."

        print(f"   ✅ Guidelines extracted")

        return guidelines


# ============================================================================
# USAGE EXAMPLE
# ============================================================================

if __name__ == "__main__":
    integrator = BrandAssetIntegrator()

    # Process logo
    brand_assets = integrator.process_logo(
        logo_path="/path/to/logo.png",
        brand_name="Lindy AI"
    )

    # Apply to design system
    from collaborative_workflow_engine import DesignSystemPlan

    design_system = DesignSystemPlan(
        colors={'primary': '#000000', 'mode': 'LIGHT'},
        typography={'platform': 'android'},
        spacing={'scale': 8},
        components={}
    )

    updated_system = integrator.apply_to_design_system(brand_assets, design_system)

    print(f"\nUpdated colors: {updated_system.colors}")
