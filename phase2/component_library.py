#!/usr/bin/env python3
"""
Component Library Builder
Pre-built templates for common mobile screens
"""

from typing import Dict, List, Optional
from dataclasses import dataclass
from pathlib import Path
import json

@dataclass
class ComponentTemplate:
    """Pre-built component template"""
    template_id: str
    name: str
    category: str  # auth, list, detail, social, payment, profile
    platform: str  # android, ios, both
    description: str
    layout_structure: str
    required_elements: List[str]
    optional_elements: List[str]
    design_tokens: Dict[str, str]
    best_for: List[str]
    stitch_prompt_template: str

class ComponentLibrary:
    """
    Library of pre-built component templates
    Speeds up generation for common screens
    """

    def __init__(self):
        self.templates: Dict[str, ComponentTemplate] = {}
        self._initialize_library()

    def _initialize_library(self):
        """Initialize library with common templates"""

        # AUTH TEMPLATES
        self.templates['login_standard'] = ComponentTemplate(
            template_id='login_standard',
            name='Standard Login',
            category='auth',
            platform='both',
            description='Email/password login with social auth options',
            layout_structure='header_logo + email_field + password_field + forgot_link + login_button + divider + social_buttons + signup_link',
            required_elements=['email_input', 'password_input', 'login_button'],
            optional_elements=['logo', 'social_auth_buttons', 'forgot_password_link', 'signup_link'],
            design_tokens={
                'input_height': '56dp/pt',
                'button_height': '48dp/pt',
                'spacing': '16dp/pt',
                'logo_size': '120dp/pt'
            },
            best_for=['apps requiring authentication', 'email-based login', 'social login integration'],
            stitch_prompt_template="""
Create a modern login screen with:
- App logo at top (centered, {logo_size})
- Email input field with icon and validation
- Password input field with show/hide toggle
- "Forgot Password?" link (right-aligned)
- Primary login button (full-width, {button_height})
- "OR" divider with horizontal lines
- Social login buttons (Google, Apple, Facebook) in row
- "Don't have an account? Sign Up" link at bottom

Style: {design_style}
Colors: Primary {primary_color}, Background {background_color}
Platform: {platform} - Follow {platform_guidelines}
Spacing: {spacing} grid
"""
        )

        self.templates['signup_standard'] = ComponentTemplate(
            template_id='signup_standard',
            name='Standard Signup',
            category='auth',
            platform='both',
            description='Registration with name, email, password',
            layout_structure='header + name_field + email_field + password_field + terms_checkbox + signup_button + login_link',
            required_elements=['name_input', 'email_input', 'password_input', 'signup_button'],
            optional_elements=['profile_photo_picker', 'terms_checkbox', 'login_link'],
            design_tokens={
                'input_height': '56dp/pt',
                'button_height': '48dp/pt',
                'spacing': '16dp/pt'
            },
            best_for=['user registration', 'account creation'],
            stitch_prompt_template="""
Create a clean signup screen with:
- Header: "Create Account" title
- Full Name input field with person icon
- Email input field with @ icon and validation
- Password input field with strength indicator
- Confirm Password input field
- Checkbox: "I agree to Terms & Conditions" with link
- Primary signup button (full-width, {button_height})
- "Already have an account? Log In" link at bottom

Style: {design_style}
Colors: Primary {primary_color}, Background {background_color}
Platform: {platform} - Follow {platform_guidelines}
Input validation: Show error states for invalid inputs
"""
        )

        # LIST VIEW TEMPLATES
        self.templates['list_card'] = ComponentTemplate(
            template_id='list_card',
            name='Card List View',
            category='list',
            platform='both',
            description='Scrollable list with card items',
            layout_structure='search_bar + filter_chips + scrollable_card_list + fab',
            required_elements=['card_list', 'card_image', 'card_title', 'card_subtitle'],
            optional_elements=['search_bar', 'filter_chips', 'floating_action_button', 'empty_state'],
            design_tokens={
                'card_height': '120dp/pt',
                'card_radius': '12dp/pt',
                'card_elevation': '2dp/pt',
                'spacing': '16dp/pt'
            },
            best_for=['product listings', 'article feeds', 'item browsing'],
            stitch_prompt_template="""
Create a card-based list view with:
- Top: Search bar with icon (56dp/pt height)
- Filter chips row (scrollable horizontally)
- Scrollable list of cards, each card contains:
  * Left: Thumbnail image ({card_height} square, {card_radius} radius)
  * Right: Title (2 lines max), Subtitle (1 line), Metadata (price/date)
  * Card has {card_elevation} shadow
  * Cards spaced {spacing} apart
- Floating Action Button (bottom-right) for "Add New"
- Empty state: "No items yet" illustration if list is empty

Style: {design_style}
Colors: Cards {surface_color}, Primary {primary_color}
Platform: {platform} - Material Design 3 / iOS HIG
"""
        )

        self.templates['list_simple'] = ComponentTemplate(
            template_id='list_simple',
            name='Simple List View',
            category='list',
            platform='both',
            description='Clean text-based list with dividers',
            layout_structure='header + scrollable_list_items + dividers',
            required_elements=['list_item', 'title', 'subtitle'],
            optional_elements=['icon', 'badge', 'chevron', 'swipe_actions'],
            design_tokens={
                'item_height': '72dp/pt',
                'icon_size': '40dp/pt',
                'spacing': '16dp/pt'
            },
            best_for=['settings screens', 'menu lists', 'simple directories'],
            stitch_prompt_template="""
Create a simple list view with:
- Header with title and optional action button
- Scrollable list items, each item:
  * Left icon (optional, {icon_size})
  * Title (bold, 16sp/pt)
  * Subtitle (gray, 14sp/pt)
  * Right: Chevron icon or badge
  * Height: {item_height}
  * Divider line between items
- Tap state: Background highlight on press

Style: {design_style}
Platform: {platform} - Native list styling
Colors: Text {text_color}, Divider {divider_color}
"""
        )

        # DETAIL VIEW TEMPLATES
        self.templates['detail_hero'] = ComponentTemplate(
            template_id='detail_hero',
            name='Hero Detail View',
            category='detail',
            platform='both',
            description='Detail screen with hero image',
            layout_structure='hero_image + back_button + title + metadata + tabs + content + action_buttons',
            required_elements=['hero_image', 'title', 'description', 'action_button'],
            optional_elements=['favorite_button', 'share_button', 'tabs', 'metadata_chips'],
            design_tokens={
                'hero_height': '300dp/pt',
                'button_height': '48dp/pt',
                'spacing': '16dp/pt'
            },
            best_for=['product details', 'article views', 'profile pages'],
            stitch_prompt_template="""
Create a detail view with:
- Hero section:
  * Large hero image ({hero_height})
  * Gradient overlay at bottom
  * Back button (top-left)
  * Favorite/Share buttons (top-right)
- Content section:
  * Title (large, 24sp/pt, bold)
  * Metadata row: Category chip, Rating, Date
  * Tabs: Overview | Details | Reviews
  * Scrollable content area with rich text
  * Collapsible sections if long content
- Bottom action bar:
  * Primary action button ({button_height}, full-width or split)
  * Secondary action (optional)

Style: {design_style}
Platform: {platform} - Smooth scrolling, collapsing toolbar
Colors: Primary {primary_color}, Surface {surface_color}
"""
        )

        # SOCIAL TEMPLATES
        self.templates['social_feed'] = ComponentTemplate(
            template_id='social_feed',
            name='Social Feed',
            category='social',
            platform='both',
            description='Infinite scroll feed with posts',
            layout_structure='header + story_row + feed_posts + bottom_nav',
            required_elements=['post_card', 'avatar', 'username', 'content', 'actions'],
            optional_elements=['stories', 'create_post_button', 'filter_tabs'],
            design_tokens={
                'avatar_size': '40dp/pt',
                'story_size': '72dp/pt',
                'spacing': '12dp/pt'
            },
            best_for=['social networks', 'community apps', 'content feeds'],
            stitch_prompt_template="""
Create a social feed with:
- Header: App logo, notifications icon, messages icon
- Stories row (horizontal scroll):
  * Circular story avatars ({story_size})
  * "Add Your Story" button first
  * Gradient rings for unviewed stories
- Feed posts (infinite scroll), each post:
  * Header: Avatar ({avatar_size}) + Username + Timestamp + Menu (...)
  * Content: Image/video (full-width) OR text post
  * Action bar: Like (heart) | Comment | Share | Save
  * Like count and "View all comments" link
  * Spacing: {spacing} between posts
- Pull-to-refresh indicator

Style: {design_style}
Platform: {platform}
Colors: Background {background_color}, Actions {primary_color}
"""
        )

        self.templates['social_profile'] = ComponentTemplate(
            template_id='social_profile',
            name='Social Profile',
            category='social',
            platform='both',
            description='User profile with stats and content grid',
            layout_structure='header + cover + avatar + stats + bio + tabs + content_grid',
            required_elements=['profile_photo', 'username', 'stats', 'content_grid'],
            optional_elements=['cover_photo', 'bio', 'website_link', 'edit_button', 'follow_button'],
            design_tokens={
                'avatar_size': '96dp/pt',
                'cover_height': '200dp/pt',
                'spacing': '16dp/pt'
            },
            best_for=['user profiles', 'creator pages', 'business profiles'],
            stitch_prompt_template="""
Create a social profile with:
- Cover photo ({cover_height}, optional)
- Profile section:
  * Avatar ({avatar_size}, circular, border)
  * Username (bold, 20sp/pt)
  * Bio (gray, 14sp/pt, 3 lines max)
  * Website link (clickable)
- Stats row (evenly spaced):
  * Posts count | Followers count | Following count
  * Tappable for detail views
- Action buttons:
  * Edit Profile (if own profile) OR Follow/Message (if other user)
- Tabs: Grid | List | Tagged
- Content grid:
  * 3 columns of square thumbnails
  * Infinite scroll

Style: {design_style}
Platform: {platform}
Colors: Primary {primary_color}, Text {text_color}
"""
        )

        # PAYMENT TEMPLATES
        self.templates['payment_checkout'] = ComponentTemplate(
            template_id='payment_checkout',
            name='Payment Checkout',
            category='payment',
            platform='both',
            description='Secure checkout with payment methods',
            layout_structure='order_summary + payment_methods + billing_info + pay_button',
            required_elements=['order_summary', 'payment_method_selector', 'total_amount', 'pay_button'],
            optional_elements=['promo_code', 'saved_cards', 'billing_address', 'terms_checkbox'],
            design_tokens={
                'card_height': '56dp/pt',
                'button_height': '56dp/pt',
                'spacing': '16dp/pt'
            },
            best_for=['e-commerce', 'subscription apps', 'in-app purchases'],
            stitch_prompt_template="""
Create a checkout screen with:
- Order Summary section:
  * Item list with thumbnails, names, quantities, prices
  * Subtotal, Tax, Shipping rows
  * Total (large, bold)
- Payment Method section:
  * Saved cards (if any) with radio selection
  * "Add New Card" option
  * Apple Pay / Google Pay buttons
  * Security badge icons
- Billing Information:
  * Address fields (collapsible if saved)
  * Email for receipt
- Promo Code field (expandable)
- Primary "Pay Now - $XX.XX" button ({button_height}, full-width)
- Security notice: "Secure payment" with lock icon

Style: {design_style}
Platform: {platform}
Colors: Primary {primary_color}, Success {success_color}
Security: Show SSL/secure badges
"""
        )

        # PROFILE TEMPLATES
        self.templates['profile_settings'] = ComponentTemplate(
            template_id='profile_settings',
            name='Profile & Settings',
            category='profile',
            platform='both',
            description='User profile with settings menu',
            layout_structure='profile_header + settings_sections + logout_button',
            required_elements=['profile_info', 'settings_list', 'logout_button'],
            optional_elements=['edit_button', 'theme_toggle', 'notification_settings'],
            design_tokens={
                'avatar_size': '80dp/pt',
                'item_height': '56dp/pt',
                'spacing': '16dp/pt'
            },
            best_for=['user settings', 'account management', 'preferences'],
            stitch_prompt_template="""
Create a profile & settings screen with:
- Profile Header:
  * Avatar ({avatar_size}, circular, with edit icon overlay)
  * Name (bold, 20sp/pt)
  * Email (gray, 14sp/pt)
  * Edit Profile button
- Settings sections (grouped with headers):
  * ACCOUNT: Email, Password, Phone Number
  * PREFERENCES: Language, Notifications, Theme (Dark/Light toggle)
  * PRIVACY: Privacy Policy, Terms of Service, Data Management
  * SUPPORT: Help Center, Report Issue, App Version
- Each item: Icon + Label + Chevron
- Logout button (red, bottom)

Style: {design_style}
Platform: {platform}
Colors: Primary {primary_color}, Danger {danger_color}
"""
        )

        print(f"✅ Component Library initialized with {len(self.templates)} templates")

    def get_template(self, screen_type: str, platform: str = 'android') -> Optional[ComponentTemplate]:
        """
        Get best matching template for screen type

        Args:
            screen_type: Type of screen (login, list, detail, etc.)
            platform: Target platform (android, ios, both)

        Returns:
            ComponentTemplate or None
        """
        screen_type_lower = screen_type.lower()

        # Direct match
        if screen_type_lower in self.templates:
            template = self.templates[screen_type_lower]
            if template.platform == 'both' or template.platform == platform:
                return template

        # Fuzzy match by category
        matches = []
        for template_id, template in self.templates.items():
            if template.platform not in ['both', platform]:
                continue

            # Check if screen type contains category
            if template.category in screen_type_lower:
                matches.append(template)
            # Check if screen type contains template keywords
            elif any(keyword in screen_type_lower for keyword in template_id.split('_')):
                matches.append(template)

        if matches:
            # Return first match (could be enhanced with scoring)
            return matches[0]

        return None

    def apply_template(
        self,
        template: ComponentTemplate,
        design_system: any,
        platform: str,
        custom_params: Dict = None
    ) -> str:
        """
        Generate Stitch prompt from template

        Args:
            template: ComponentTemplate to use
            design_system: DesignSystemPlan
            platform: Target platform
            custom_params: Custom parameters to override defaults

        Returns:
            Stitch-ready prompt string
        """
        # Build parameters from design system and template
        params = {
            'design_style': design_system.colors.get('mode', 'LIGHT').lower() + ' mode, modern, clean',
            'primary_color': design_system.colors.get('primary', '#007AFF'),
            'background_color': design_system.colors.get('background', '#FFFFFF'),
            'surface_color': design_system.colors.get('surface', '#F5F5F5'),
            'text_color': design_system.colors.get('text_primary', '#000000'),
            'success_color': '#4CAF50',
            'danger_color': '#F44336',
            'divider_color': '#E0E0E0',
            'platform': 'Material Design 3' if platform == 'android' else 'iOS Human Interface Guidelines',
            'platform_guidelines': 'Material Design 3' if platform == 'android' else 'iOS HIG',
            'spacing': design_system.spacing.get('padding', '16dp/pt'),
        }

        # Add template-specific tokens
        params.update(template.design_tokens)

        # Override with custom params
        if custom_params:
            params.update(custom_params)

        # Format template
        prompt = template.stitch_prompt_template.format(**params)

        return prompt

    def list_templates(self, category: str = None, platform: str = None) -> List[ComponentTemplate]:
        """
        List available templates

        Args:
            category: Filter by category (auth, list, detail, social, payment, profile)
            platform: Filter by platform (android, ios, both)

        Returns:
            List of ComponentTemplate
        """
        templates = list(self.templates.values())

        if category:
            templates = [t for t in templates if t.category == category]

        if platform:
            templates = [t for t in templates if t.platform in ['both', platform]]

        return templates

    def get_template_info(self, template_id: str) -> Dict:
        """Get detailed info about a template"""
        if template_id not in self.templates:
            return None

        template = self.templates[template_id]

        return {
            'id': template.template_id,
            'name': template.name,
            'category': template.category,
            'platform': template.platform,
            'description': template.description,
            'required_elements': template.required_elements,
            'optional_elements': template.optional_elements,
            'best_for': template.best_for
        }

    def suggest_template(self, screen_description: str, platform: str) -> Optional[ComponentTemplate]:
        """
        Suggest best template based on description

        Args:
            screen_description: Natural language description
            platform: Target platform

        Returns:
            Best matching ComponentTemplate or None
        """
        description_lower = screen_description.lower()

        # Keyword matching
        keyword_scores = {}

        for template_id, template in self.templates.items():
            if template.platform not in ['both', platform]:
                continue

            score = 0

            # Check category
            if template.category in description_lower:
                score += 10

            # Check template name words
            for word in template.name.lower().split():
                if word in description_lower:
                    score += 5

            # Check "best for" matches
            for use_case in template.best_for:
                if use_case.lower() in description_lower:
                    score += 3

            # Check required elements
            for element in template.required_elements:
                if element.lower().replace('_', ' ') in description_lower:
                    score += 2

            if score > 0:
                keyword_scores[template_id] = score

        if keyword_scores:
            # Return highest scoring template
            best_template_id = max(keyword_scores, key=keyword_scores.get)
            return self.templates[best_template_id]

        return None

    def create_custom_template(
        self,
        name: str,
        category: str,
        platform: str,
        description: str,
        layout_structure: str,
        required_elements: List[str],
        stitch_prompt: str
    ) -> ComponentTemplate:
        """
        Create a custom template

        Args:
            name: Template name
            category: Category (auth, list, detail, social, payment, profile)
            platform: Platform (android, ios, both)
            description: Description
            layout_structure: Layout structure description
            required_elements: List of required elements
            stitch_prompt: Stitch prompt template with {placeholder} syntax

        Returns:
            ComponentTemplate
        """
        template_id = f"custom_{name.lower().replace(' ', '_')}"

        template = ComponentTemplate(
            template_id=template_id,
            name=name,
            category=category,
            platform=platform,
            description=description,
            layout_structure=layout_structure,
            required_elements=required_elements,
            optional_elements=[],
            design_tokens={},
            best_for=[],
            stitch_prompt_template=stitch_prompt
        )

        self.templates[template_id] = template

        print(f"✅ Custom template '{name}' created (ID: {template_id})")

        return template


# ============================================================================
# USAGE EXAMPLE
# ============================================================================

if __name__ == "__main__":
    library = ComponentLibrary()

    # List all templates
    print("\n📚 Available Templates:")
    for template in library.list_templates():
        print(f"   • {template.name} ({template.category}) - {template.platform}")

    # Get template for login
    print("\n🔍 Looking for login template...")
    login_template = library.get_template('login', platform='android')
    if login_template:
        print(f"   Found: {login_template.name}")
        print(f"   Description: {login_template.description}")

    # Suggest template from description
    print("\n💡 Suggesting template for: 'screen to show list of products'")
    suggested = library.suggest_template('screen to show list of products', 'android')
    if suggested:
        print(f"   Suggested: {suggested.name}")
        print(f"   Best for: {', '.join(suggested.best_for)}")
