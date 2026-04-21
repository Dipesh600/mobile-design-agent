#!/usr/bin/env python3
"""
Meta-Supervisor - The Authoritative Oversight System
Acts like a demanding client who ensures nothing is missed

RESPONSIBILITIES:
1. Screen Coverage Analysis - "Did you generate ALL necessary screens?"
2. Quality Gate Enforcement - "Is this good enough? No? Try again!"
3. Gap Detection - "You missed the settings screen!"
4. Completeness Validation - "Where's the error state? Loading state?"
5. Flow Verification - "How does user get from login to home?"
6. Iterative Refinement - "This doesn't match requirements. Redo it."
"""

import json
from typing import Dict, List, Optional, Set, Tuple
from dataclasses import dataclass, asdict
from enum import Enum

# ============================================================================
# DATA STRUCTURES
# ============================================================================

class ScreenCategory(Enum):
    """Categories of screens every app needs"""
    AUTHENTICATION = "authentication"  # Login, signup, forgot password
    CORE_FUNCTIONALITY = "core"  # Main features
    NAVIGATION = "navigation"  # Home, dashboard
    USER_MANAGEMENT = "user"  # Profile, settings
    CONTENT_DISPLAY = "content"  # List, detail, search
    TRANSACTIONAL = "transaction"  # Cart, checkout, confirmation
    AUXILIARY = "auxiliary"  # About, help, error states

class ScreenState(Enum):
    """Different states screens need to handle"""
    EMPTY = "empty"
    LOADING = "loading"
    ERROR = "error"
    SUCCESS = "success"
    PARTIAL = "partial"

class QualityGate(Enum):
    """Quality checkpoints"""
    REQUIREMENTS_MET = "requirements"
    NAVIGATION_CLEAR = "navigation"
    ACCESSIBILITY_COMPLIANT = "accessibility"
    PLATFORM_GUIDELINES = "platform"
    DESIGN_CONSISTENCY = "consistency"
    ERROR_HANDLING = "errors"

@dataclass
class ScreenRequirement:
    """What a screen must have"""
    screen_name: str
    category: ScreenCategory
    must_have_components: List[str]
    must_handle_states: List[ScreenState]
    navigation_from: List[str]
    navigation_to: List[str]
    accessibility_requirements: List[str]
    priority: int  # 1=critical, 2=important, 3=nice-to-have

@dataclass
class Gap:
    """Something that's missing"""
    type: str  # screen, state, component, navigation
    severity: str  # critical, high, medium, low
    description: str
    recommendation: str
    required_for: Optional[str] = None

@dataclass
class SupervisionReport:
    """Complete oversight report"""
    total_screens_required: int
    total_screens_generated: int
    coverage_percentage: float
    gaps: List[Gap]
    quality_gates_passed: List[QualityGate]
    quality_gates_failed: List[QualityGate]
    missing_screens: List[str]
    missing_states: Dict[str, List[ScreenState]]
    navigation_issues: List[str]
    recommendations: List[str]
    approved: bool
    next_actions: List[str]

# ============================================================================
# SCREEN REQUIREMENTS ANALYZER
# ============================================================================

class ScreenRequirementsAnalyzer:
    """Determines ALL screens an app needs based on description"""

    def analyze_app_requirements(
        self,
        app_description: str,
        app_type: str,
        user_specified_screens: List[str],
        platform: str,
        special_features: str
    ) -> List[ScreenRequirement]:
        """Analyze what screens are ACTUALLY needed"""

        print("\n" + "="*70)
        print("🔍 META-SUPERVISOR: ANALYZING REQUIREMENTS")
        print("="*70)

        requirements = []

        # 1. AUTHENTICATION (almost always needed)
        if not any(s in app_description.lower() for s in ["public", "no login", "anonymous"]):
            requirements.extend(self._get_auth_screens(platform))

        # 2. CORE FUNCTIONALITY (from user input + inference)
        requirements.extend(self._infer_core_screens(
            app_description, user_specified_screens, platform
        ))

        # 3. NAVIGATION (home/dashboard - always needed)
        requirements.extend(self._get_navigation_screens(platform))

        # 4. USER MANAGEMENT (settings, profile)
        requirements.extend(self._get_user_management_screens(platform))

        # 5. CONTENT SCREENS (list, detail, search)
        requirements.extend(self._infer_content_screens(
            app_description, special_features, platform
        ))

        # 6. AUXILIARY (error, loading, empty states)
        requirements.extend(self._get_auxiliary_screens(platform))

        # Remove duplicates
        seen = set()
        unique_requirements = []
        for req in requirements:
            if req.screen_name not in seen:
                seen.add(req.screen_name)
                unique_requirements.append(req)

        print(f"\n📊 Analysis Complete:")
        print(f"   Total Screens Required: {len(unique_requirements)}")
        print(f"   By Category:")

        category_counts = {}
        for req in unique_requirements:
            cat = req.category.value
            category_counts[cat] = category_counts.get(cat, 0) + 1

        for cat, count in sorted(category_counts.items()):
            print(f"     {cat}: {count} screens")

        return unique_requirements

    def _get_auth_screens(self, platform: str) -> List[ScreenRequirement]:
        """Authentication screens"""
        return [
            ScreenRequirement(
                screen_name="Login",
                category=ScreenCategory.AUTHENTICATION,
                must_have_components=["Email/Username field", "Password field", "Login button"],
                must_handle_states=[ScreenState.EMPTY, ScreenState.LOADING, ScreenState.ERROR],
                navigation_from=["Splash", "Signup"],
                navigation_to=["Home", "Forgot Password"],
                accessibility_requirements=["Labels on inputs", "Error messages", "Touch targets >44pt"],
                priority=1
            ),
            ScreenRequirement(
                screen_name="Signup",
                category=ScreenCategory.AUTHENTICATION,
                must_have_components=["Email field", "Password field", "Confirm password", "Terms acceptance"],
                must_handle_states=[ScreenState.EMPTY, ScreenState.LOADING, ScreenState.ERROR, ScreenState.SUCCESS],
                navigation_from=["Login"],
                navigation_to=["Home", "Email Verification"],
                accessibility_requirements=["Field labels", "Password requirements visible", "Error messages"],
                priority=2
            ),
            ScreenRequirement(
                screen_name="Forgot Password",
                category=ScreenCategory.AUTHENTICATION,
                must_have_components=["Email field", "Submit button"],
                must_handle_states=[ScreenState.EMPTY, ScreenState.LOADING, ScreenState.SUCCESS],
                navigation_from=["Login"],
                navigation_to=["Login", "Email Sent Confirmation"],
                accessibility_requirements=["Clear instructions", "Field label"],
                priority=2
            )
        ]

    def _get_navigation_screens(self, platform: str) -> List[ScreenRequirement]:
        """Navigation/Home screens"""
        return [
            ScreenRequirement(
                screen_name="Home",
                category=ScreenCategory.NAVIGATION,
                must_have_components=["Navigation", "Main content area", "Action buttons"],
                must_handle_states=[ScreenState.EMPTY, ScreenState.LOADING, ScreenState.SUCCESS],
                navigation_from=["Login", "All screens"],
                navigation_to=["All main sections"],
                accessibility_requirements=["Navigation labels", "Content hierarchy"],
                priority=1
            )
        ]

    def _get_user_management_screens(self, platform: str) -> List[ScreenRequirement]:
        """User profile and settings"""
        return [
            ScreenRequirement(
                screen_name="Profile",
                category=ScreenCategory.USER_MANAGEMENT,
                must_have_components=["User info display", "Edit button", "Logout"],
                must_handle_states=[ScreenState.LOADING, ScreenState.SUCCESS],
                navigation_from=["Home", "Settings"],
                navigation_to=["Edit Profile", "Settings"],
                accessibility_requirements=["Avatar alt text", "Readable text"],
                priority=2
            ),
            ScreenRequirement(
                screen_name="Settings",
                category=ScreenCategory.USER_MANAGEMENT,
                must_have_components=["Settings list", "Toggle switches", "Save button"],
                must_handle_states=[ScreenState.LOADING, ScreenState.SUCCESS],
                navigation_from=["Profile", "Home"],
                navigation_to=["Profile", "About"],
                accessibility_requirements=["Setting labels", "Toggle states clear"],
                priority=2
            )
        ]

    def _get_auxiliary_screens(self, platform: str) -> List[ScreenRequirement]:
        """Error, loading, empty states"""
        return [
            ScreenRequirement(
                screen_name="Error State",
                category=ScreenCategory.AUXILIARY,
                must_have_components=["Error icon", "Error message", "Retry button"],
                must_handle_states=[ScreenState.ERROR],
                navigation_from=["Any screen"],
                navigation_to=["Previous screen", "Home"],
                accessibility_requirements=["Clear error message", "Action button"],
                priority=3
            ),
            ScreenRequirement(
                screen_name="Empty State",
                category=ScreenCategory.AUXILIARY,
                must_have_components=["Empty icon", "Explanation text", "Call to action"],
                must_handle_states=[ScreenState.EMPTY],
                navigation_from=["List screens"],
                navigation_to=["Add content", "Home"],
                accessibility_requirements=["Descriptive message", "Action button"],
                priority=3
            )
        ]

    def _infer_core_screens(
        self,
        description: str,
        user_screens: List[str],
        platform: str
    ) -> List[ScreenRequirement]:
        """Infer core functionality screens from description"""
        screens = []

        # Use user-specified screens as base
        for screen_type in user_screens:
            screens.append(ScreenRequirement(
                screen_name=f"{screen_type.title()} Screen",
                category=ScreenCategory.CORE_FUNCTIONALITY,
                must_have_components=self._infer_components(screen_type, platform),
                must_handle_states=[ScreenState.LOADING, ScreenState.SUCCESS, ScreenState.ERROR],
                navigation_from=["Home"],
                navigation_to=["Home", "Detail"],
                accessibility_requirements=["Content labels", "Navigation clear"],
                priority=1
            ))

        return screens

    def _infer_content_screens(
        self,
        description: str,
        features: str,
        platform: str
    ) -> List[ScreenRequirement]:
        """Infer content display screens"""
        screens = []

        # Check for list/detail pattern
        if any(word in description.lower() for word in ["list", "browse", "search", "opportunities", "items"]):
            if "list" not in [s.lower() for s in description.split()]:
                screens.append(ScreenRequirement(
                    screen_name="List View",
                    category=ScreenCategory.CONTENT_DISPLAY,
                    must_have_components=["List container", "List items", "Filter/Search"],
                    must_handle_states=[ScreenState.EMPTY, ScreenState.LOADING, ScreenState.SUCCESS],
                    navigation_from=["Home"],
                    navigation_to=["Detail View"],
                    accessibility_requirements=["List item labels", "Loading indicator"],
                    priority=1
                ))

        # Check for detail view
        if any(word in description.lower() for word in ["detail", "view", "information", "profile"]):
            if "detail" not in [s.lower() for s in description.split()]:
                screens.append(ScreenRequirement(
                    screen_name="Detail View",
                    category=ScreenCategory.CONTENT_DISPLAY,
                    must_have_components=["Content display", "Action buttons", "Back navigation"],
                    must_handle_states=[ScreenState.LOADING, ScreenState.SUCCESS, ScreenState.ERROR],
                    navigation_from=["List View"],
                    navigation_to=["List View", "Related content"],
                    accessibility_requirements=["Content hierarchy", "Action labels"],
                    priority=1
                ))

        return screens

    def _infer_components(self, screen_type: str, platform: str) -> List[str]:
        """Infer components based on screen type"""
        component_map = {
            "login": ["Email field", "Password field", "Login button", "Sign up link"],
            "list": ["List container", "List items", "Search/Filter", "Empty state"],
            "detail": ["Content area", "Action buttons", "Images", "Back button"],
            "profile": ["Avatar", "User info", "Edit button", "Settings link"],
            "settings": ["List of settings", "Toggle switches", "Save button"],
            "home": ["Navigation", "Content sections", "Action buttons", "Status indicators"]
        }

        return component_map.get(screen_type.lower(), ["Content area", "Navigation", "Actions"])

# ============================================================================
# GAP DETECTOR
# ============================================================================

class GapDetector:
    """Detects what's missing"""

    def detect_gaps(
        self,
        required_screens: List[ScreenRequirement],
        generated_screens: List[Dict],
        app_description: str
    ) -> List[Gap]:
        """Find all gaps"""

        print("\n" + "="*70)
        print("🔍 META-SUPERVISOR: DETECTING GAPS")
        print("="*70)

        gaps = []

        # 1. Missing Screens
        required_screen_names = {req.screen_name.lower() for req in required_screens}
        generated_screen_names = {screen.get('title', '').lower() for screen in generated_screens}

        missing_screens = required_screen_names - generated_screen_names

        for req in required_screens:
            if req.screen_name.lower() in missing_screens:
                severity = "critical" if req.priority == 1 else "high" if req.priority == 2 else "medium"

                gaps.append(Gap(
                    type="screen",
                    severity=severity,
                    description=f"Missing {req.screen_name} ({req.category.value})",
                    recommendation=f"Generate {req.screen_name} with components: {', '.join(req.must_have_components[:3])}",
                    required_for=f"{req.category.value} functionality"
                ))

        # 2. Missing States (empty, loading, error)
        # Check if generated screens handle different states
        for req in required_screens:
            if req.screen_name.lower() not in missing_screens:
                # Screen exists, but does it handle all states?
                for state in req.must_handle_states:
                    if state in [ScreenState.EMPTY, ScreenState.ERROR]:
                        gaps.append(Gap(
                            type="state",
                            severity="medium",
                            description=f"{req.screen_name} needs {state.value} state",
                            recommendation=f"Add {state.value} state design for {req.screen_name}",
                            required_for="Complete user experience"
                        ))

        # 3. Navigation Gaps
        # Check if navigation flows are complete
        for req in required_screens:
            if req.screen_name.lower() not in missing_screens:
                for nav_to in req.navigation_to:
                    if nav_to.lower() not in generated_screen_names and nav_to.lower() not in ["all main sections", "any screen"]:
                        gaps.append(Gap(
                            type="navigation",
                            severity="high",
                            description=f"Cannot navigate from {req.screen_name} to {nav_to}",
                            recommendation=f"Generate {nav_to} screen or update {req.screen_name} navigation",
                            required_for="Complete user flow"
                        ))

        print(f"\n📊 Gap Analysis:")
        print(f"   Total Gaps Found: {len(gaps)}")

        severity_counts = {}
        for gap in gaps:
            severity_counts[gap.severity] = severity_counts.get(gap.severity, 0) + 1

        for severity, count in sorted(severity_counts.items()):
            print(f"     {severity.title()}: {count}")

        return gaps

# ============================================================================
# QUALITY GATE ENFORCER
# ============================================================================

class QualityGateEnforcer:
    """Enforces quality standards"""

    def evaluate_quality_gates(
        self,
        generated_screens: List[Dict],
        requirements: List[ScreenRequirement],
        platform: str
    ) -> Tuple[List[QualityGate], List[QualityGate]]:
        """Check if quality gates are met"""

        print("\n" + "="*70)
        print("🎯 META-SUPERVISOR: QUALITY GATE ENFORCEMENT")
        print("="*70)

        passed = []
        failed = []

        # Gate 1: Requirements Met
        if self._check_requirements_met(generated_screens, requirements):
            passed.append(QualityGate.REQUIREMENTS_MET)
        else:
            failed.append(QualityGate.REQUIREMENTS_MET)

        # Gate 2: Navigation Clear
        if self._check_navigation_clear(generated_screens):
            passed.append(QualityGate.NAVIGATION_CLEAR)
        else:
            failed.append(QualityGate.NAVIGATION_CLEAR)

        # Gate 3: Platform Guidelines
        if self._check_platform_guidelines(generated_screens, platform):
            passed.append(QualityGate.PLATFORM_GUIDELINES)
        else:
            failed.append(QualityGate.PLATFORM_GUIDELINES)

        # Gate 4: Design Consistency
        if len(generated_screens) >= 2 and self._check_design_consistency(generated_screens):
            passed.append(QualityGate.DESIGN_CONSISTENCY)
        else:
            failed.append(QualityGate.DESIGN_CONSISTENCY)

        print(f"\n✅ Passed: {len(passed)}/{len(passed) + len(failed)}")
        print(f"❌ Failed: {len(failed)}/{len(passed) + len(failed)}")

        return passed, failed

    def _check_requirements_met(
        self,
        screens: List[Dict],
        requirements: List[ScreenRequirement]
    ) -> bool:
        """Check if critical requirements are met"""
        critical_reqs = [r for r in requirements if r.priority == 1]
        generated_names = {s.get('title', '').lower() for s in screens}

        met_count = sum(1 for req in critical_reqs if req.screen_name.lower() in generated_names)
        return met_count >= len(critical_reqs) * 0.8  # 80% threshold

    def _check_navigation_clear(self, screens: List[Dict]) -> bool:
        """Check if navigation is present"""
        # Simple heuristic: check if screens have navigation components
        return len(screens) > 0  # Placeholder

    def _check_platform_guidelines(self, screens: List[Dict], platform: str) -> bool:
        """Check if platform guidelines followed"""
        # Heuristic: check if titles suggest platform compliance
        platform_keywords = {
            "android": ["material", "card", "fab"],
            "ios": ["navigation", "tab", "stack"]
        }
        return True  # Placeholder

    def _check_design_consistency(self, screens: List[Dict]) -> bool:
        """Check if designs are consistent"""
        return True  # Placeholder - would check colors, fonts, spacing

# ============================================================================
# META-SUPERVISOR
# ============================================================================

class MetaSupervisor:
    """The authoritative oversight system"""

    def __init__(self):
        self.requirements_analyzer = ScreenRequirementsAnalyzer()
        self.gap_detector = GapDetector()
        self.quality_enforcer = QualityGateEnforcer()

    def supervise(
        self,
        app_name: str,
        app_description: str,
        app_type: str,
        user_specified_screens: List[str],
        generated_screens: List[Dict],
        platform: str,
        special_features: str = ""
    ) -> SupervisionReport:
        """Complete supervision and oversight"""

        print("\n" + "="*70)
        print("👁️  META-SUPERVISOR: STARTING OVERSIGHT")
        print("="*70)
        print(f"   App: {app_name}")
        print(f"   Platform: {platform}")
        print(f"   User Specified Screens: {len(user_specified_screens)}")
        print(f"   Generated Screens: {len(generated_screens)}")

        # Step 1: Analyze what's ACTUALLY needed
        requirements = self.requirements_analyzer.analyze_app_requirements(
            app_description, app_type, user_specified_screens, platform, special_features
        )

        # Step 2: Detect gaps
        gaps = self.gap_detector.detect_gaps(
            requirements, generated_screens, app_description
        )

        # Step 3: Enforce quality gates
        passed_gates, failed_gates = self.quality_enforcer.evaluate_quality_gates(
            generated_screens, requirements, platform
        )

        # Step 4: Calculate coverage
        required_screen_names = {req.screen_name.lower() for req in requirements}
        generated_screen_names = {screen.get('title', '').lower() for screen in generated_screens}
        missing_screens = list(required_screen_names - generated_screen_names)

        coverage = (len(generated_screen_names) / len(required_screen_names)) * 100 if requirements else 0

        # Step 5: Analyze missing states
        missing_states = {}
        for req in requirements:
            if req.screen_name.lower() not in missing_screens:
                for state in req.must_handle_states:
                    if state in [ScreenState.EMPTY, ScreenState.ERROR]:
                        missing_states.setdefault(req.screen_name, []).append(state)

        # Step 6: Check navigation
        navigation_issues = []
        for gap in gaps:
            if gap.type == "navigation":
                navigation_issues.append(gap.description)

        # Step 7: Generate recommendations
        recommendations = self._generate_recommendations(gaps, requirements, generated_screens)

        # Step 8: Approval decision
        critical_gaps = [g for g in gaps if g.severity == "critical"]
        approved = len(critical_gaps) == 0 and coverage >= 70

        # Step 9: Next actions
        next_actions = self._determine_next_actions(gaps, approved)

        # Create report
        report = SupervisionReport(
            total_screens_required=len(requirements),
            total_screens_generated=len(generated_screens),
            coverage_percentage=coverage,
            gaps=gaps,
            quality_gates_passed=passed_gates,
            quality_gates_failed=failed_gates,
            missing_screens=missing_screens,
            missing_states=missing_states,
            navigation_issues=navigation_issues,
            recommendations=recommendations,
            approved=approved,
            next_actions=next_actions
        )

        self._print_report(report)

        return report

    def _generate_recommendations(
        self,
        gaps: List[Gap],
        requirements: List[ScreenRequirement],
        generated_screens: List[Dict]
    ) -> List[str]:
        """Generate actionable recommendations"""
        recommendations = []

        # Priority 1: Critical screens
        critical_gaps = [g for g in gaps if g.severity == "critical"]
        if critical_gaps:
            recommendations.append(f"URGENT: Generate {len(critical_gaps)} critical screens first")
            for gap in critical_gaps[:3]:
                recommendations.append(f"  - {gap.recommendation}")

        # Priority 2: High severity gaps
        high_gaps = [g for g in gaps if g.severity == "high"]
        if high_gaps:
            recommendations.append(f"HIGH: Address {len(high_gaps)} high-priority issues")

        # Priority 3: State handling
        state_gaps = [g for g in gaps if g.type == "state"]
        if state_gaps:
            recommendations.append(f"Add empty/error states for better UX ({len(state_gaps)} screens)")

        return recommendations

    def _determine_next_actions(self, gaps: List[Gap], approved: bool) -> List[str]:
        """Determine what to do next"""
        if approved:
            return [
                "✅ Quality gates passed",
                "Proceed to asset download and packaging",
                "Consider adding nice-to-have screens"
            ]

        actions = []

        # Group gaps by type
        screen_gaps = [g for g in gaps if g.type == "screen" and g.severity in ["critical", "high"]]
        if screen_gaps:
            actions.append(f"Generate {len(screen_gaps)} missing critical screens")
            for gap in screen_gaps[:5]:
                actions.append(f"  → {gap.recommendation}")

        navigation_gaps = [g for g in gaps if g.type == "navigation"]
        if navigation_gaps:
            actions.append(f"Fix {len(navigation_gaps)} navigation issues")

        state_gaps = [g for g in gaps if g.type == "state"]
        if state_gaps:
            actions.append(f"Add {len(state_gaps)} state variations")

        if not actions:
            actions.append("Address quality gate failures")

        return actions

    def _print_report(self, report: SupervisionReport):
        """Print supervision report"""
        print("\n" + "="*70)
        print("📊 META-SUPERVISOR: FINAL REPORT")
        print("="*70)

        print(f"\n📱 Screen Coverage:")
        print(f"   Required: {report.total_screens_required}")
        print(f"   Generated: {report.total_screens_generated}")
        print(f"   Coverage: {report.coverage_percentage:.1f}%")

        if report.missing_screens:
            print(f"\n❌ Missing Screens ({len(report.missing_screens)}):")
            for screen in report.missing_screens[:10]:
                print(f"   - {screen}")

        print(f"\n🎯 Quality Gates:")
        print(f"   Passed: {len(report.quality_gates_passed)}")
        for gate in report.quality_gates_passed:
            print(f"     ✅ {gate.value}")
        print(f"   Failed: {len(report.quality_gates_failed)}")
        for gate in report.quality_gates_failed:
            print(f"     ❌ {gate.value}")

        print(f"\n🔍 Gaps Found: {len(report.gaps)}")
        critical = sum(1 for g in report.gaps if g.severity == "critical")
        high = sum(1 for g in report.gaps if g.severity == "high")
        print(f"   Critical: {critical}, High: {high}")

        print(f"\n💡 Top Recommendations:")
        for rec in report.recommendations[:5]:
            print(f"   • {rec}")

        print(f"\n🎯 Approval Status: {'✅ APPROVED' if report.approved else '❌ NOT APPROVED'}")

        print(f"\n📋 Next Actions:")
        for action in report.next_actions[:5]:
            print(f"   {action}")


# ============================================================================
# TESTING
# ============================================================================

if __name__ == "__main__":
    # Test the supervisor
    supervisor = MetaSupervisor()

    # Simulate Lindy AI app
    generated_screens = [
        {"title": "Micro-Volunteer Login Screen", "id": "1"},
        {"title": "Volunteer Opportunity List", "id": "2"},
        {"title": "Volunteer Task Details", "id": "3"}
    ]

    report = supervisor.supervise(
        app_name="Lindy AI",
        app_description="Matches people with micro-volunteering opportunities during calendar gaps",
        app_type="community",
        user_specified_screens=["login", "list", "detail"],
        generated_screens=generated_screens,
        platform="android",
        special_features="Calendar integration, location-based matching"
    )

    print(f"\n{'='*70}")
    print(f"FINAL VERDICT: {'APPROVED ✅' if report.approved else 'NEEDS WORK ❌'}")
    print(f"{'='*70}")
