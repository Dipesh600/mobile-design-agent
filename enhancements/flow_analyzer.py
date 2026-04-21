#!/usr/bin/env python3
"""
Smart Flow Analyzer
Validates user journeys and navigation completeness
"""

from typing import Dict, List, Set, Tuple
from dataclasses import dataclass
from collections import defaultdict
import networkx as nx

@dataclass
class FlowIssue:
    """Navigation/flow issue"""
    type: str  # dead_end, orphan, missing_screen, broken_path
    severity: str  # critical, high, medium, low
    screen: str
    description: str
    recommendation: str

@dataclass
class FlowReport:
    """Complete flow analysis"""
    flow_complete: bool
    critical_paths_valid: bool
    issues: List[FlowIssue]
    missing_screens: List[str]
    dead_ends: List[str]
    orphans: List[str]
    navigation_graph: nx.DiGraph

class FlowAnalyzer:
    """
    Analyzes screen flows and navigation paths
    Ensures users can complete critical journeys
    """

    # Common app type flows
    CRITICAL_FLOWS = {
        "e-commerce": [
            ["login", "browse", "detail", "cart", "checkout", "confirmation"],
            ["browse", "search", "detail", "cart"],
            ["profile", "orders", "order_detail"]
        ],
        "social": [
            ["login", "feed", "profile"],
            ["feed", "create_post", "feed"],
            ["feed", "post_detail", "comments"],
            ["profile", "settings", "logout"]
        ],
        "productivity": [
            ["login", "home", "create", "list"],
            ["home", "detail", "edit", "save"],
            ["home", "settings", "profile"]
        ],
        "community": [
            ["login", "home", "opportunities", "detail"],
            ["home", "profile", "settings"],
            ["opportunities", "detail", "accept", "confirmation"]
        ],
        "finance": [
            ["login", "dashboard", "transactions", "detail"],
            ["dashboard", "transfer", "confirmation"],
            ["dashboard", "settings", "security"]
        ]
    }

    def __init__(self):
        self.graph = nx.DiGraph()

    def analyze(
        self,
        screens: List[any],  # List of ScreenPlan or GeneratedScreen objects
        app_type: str = "general",
        app_description: str = ""
    ) -> FlowReport:
        """
        Analyze navigation flow and user journeys

        Args:
            screens: List of screen objects
            app_type: Type of app (e-commerce, social, productivity, etc.)
            app_description: Description of the app

        Returns:
            FlowReport with all issues and recommendations
        """
        print(f"\n🔀 Analyzing navigation flows...")
        print(f"   App Type: {app_type}")
        print(f"   Screens: {len(screens)}")

        # Build navigation graph
        self.graph = self._build_navigation_graph(screens)

        issues = []
        missing_screens = []
        dead_ends = []
        orphans = []

        # 1. Find dead ends (screens with no exit)
        dead_ends = self._find_dead_ends(screens)
        for screen_name in dead_ends:
            issues.append(FlowIssue(
                type="dead_end",
                severity="high",
                screen=screen_name,
                description=f"{screen_name} has no navigation exit",
                recommendation="Add navigation to home, back button, or other screens"
            ))

        # 2. Find orphaned screens (unreachable)
        orphans = self._find_orphans(screens)
        for screen_name in orphans:
            issues.append(FlowIssue(
                type="orphan",
                severity="high",
                screen=screen_name,
                description=f"{screen_name} is not reachable from any other screen",
                recommendation="Add navigation from home or other key screens"
            ))

        # 3. Validate critical paths for app type
        if app_type in self.CRITICAL_FLOWS:
            path_issues, missing = self._validate_critical_paths(
                screens, self.CRITICAL_FLOWS[app_type]
            )
            issues.extend(path_issues)
            missing_screens.extend(missing)

        # 4. Check authentication flow
        auth_issues = self._check_authentication_flow(screens)
        issues.extend(auth_issues)

        # 5. Check navigation consistency
        consistency_issues = self._check_navigation_consistency(screens)
        issues.extend(consistency_issues)

        # Determine if flows are complete
        critical_issues = [i for i in issues if i.severity in ["critical", "high"]]
        flow_complete = len(critical_issues) == 0
        critical_paths_valid = len(missing_screens) == 0

        report = FlowReport(
            flow_complete=flow_complete,
            critical_paths_valid=critical_paths_valid,
            issues=issues,
            missing_screens=list(set(missing_screens)),
            dead_ends=dead_ends,
            orphans=orphans,
            navigation_graph=self.graph
        )

        self._print_report(report)

        return report

    def _build_navigation_graph(self, screens: List[any]) -> nx.DiGraph:
        """Build directed graph of screen navigation"""
        graph = nx.DiGraph()

        for screen in screens:
            screen_name = self._get_screen_name(screen)
            graph.add_node(screen_name)

            # Get navigation targets
            nav_targets = self._get_navigation_targets(screen)

            for target in nav_targets:
                graph.add_edge(screen_name, target)

        return graph

    def _get_screen_name(self, screen: any) -> str:
        """Extract screen name from screen object"""
        if hasattr(screen, 'name'):
            return screen.name.lower()
        elif hasattr(screen, 'title'):
            return screen.title.lower()
        elif isinstance(screen, dict):
            return screen.get('name', screen.get('title', 'unknown')).lower()
        return 'unknown'

    def _get_navigation_targets(self, screen: any) -> List[str]:
        """Extract navigation targets from screen"""
        targets = []

        if hasattr(screen, 'navigation_to'):
            targets = [t.lower() for t in screen.navigation_to]
        elif hasattr(screen, 'plan') and hasattr(screen.plan, 'navigation_to'):
            targets = [t.lower() for t in screen.plan.navigation_to]
        elif isinstance(screen, dict) and 'navigation_to' in screen:
            targets = [t.lower() for t in screen['navigation_to']]

        # Filter out generic targets
        filtered = []
        for target in targets:
            if target not in ['all main sections', 'any screen', 'home', 'back', 'previous screen']:
                filtered.append(target)
            elif target == 'home':
                filtered.append('home')  # Keep 'home' as it's specific

        return filtered

    def _find_dead_ends(self, screens: List[any]) -> List[str]:
        """Find screens with no outgoing navigation"""
        dead_ends = []

        terminal_screen_types = ['confirmation', 'success', 'thank you', 'complete', 'logout']

        for screen in screens:
            screen_name = self._get_screen_name(screen)

            # Check if it's a terminal screen (these are allowed to be dead ends)
            is_terminal = any(t in screen_name for t in terminal_screen_types)

            if not is_terminal:
                # Check if it has outgoing edges
                out_degree = self.graph.out_degree(screen_name)
                if out_degree == 0:
                    dead_ends.append(screen_name)

        return dead_ends

    def _find_orphans(self, screens: List[any]) -> List[str]:
        """Find screens that can't be reached"""
        orphans = []

        entry_screen_types = ['login', 'splash', 'onboarding', 'welcome', 'home', 'landing']

        for screen in screens:
            screen_name = self._get_screen_name(screen)

            # Check if it's an entry screen (allowed to have no incoming edges)
            is_entry = any(t in screen_name for t in entry_screen_types)

            if not is_entry:
                # Check if it has incoming edges
                in_degree = self.graph.in_degree(screen_name)
                if in_degree == 0:
                    orphans.append(screen_name)

        return orphans

    def _validate_critical_paths(
        self,
        screens: List[any],
        critical_paths: List[List[str]]
    ) -> Tuple[List[FlowIssue], List[str]]:
        """Validate that critical user journeys are possible"""
        issues = []
        missing_screens = []

        screen_names = {self._get_screen_name(s) for s in screens}

        for path in critical_paths:
            # Check if all screens in path exist
            path_missing = []
            for screen_type in path:
                # Check if any screen matches this type
                matches = [s for s in screen_names if screen_type in s or s in screen_type]
                if not matches:
                    path_missing.append(screen_type)

            if path_missing:
                missing_screens.extend(path_missing)
                issues.append(FlowIssue(
                    type="missing_screen",
                    severity="critical",
                    screen=", ".join(path_missing),
                    description=f"Critical path incomplete: missing {', '.join(path_missing)}",
                    recommendation=f"Add screens: {', '.join(path_missing)}"
                ))

        return issues, missing_screens

    def _check_authentication_flow(self, screens: List[any]) -> List[FlowIssue]:
        """Check if authentication flow is complete"""
        issues = []

        screen_names = {self._get_screen_name(s) for s in screens}

        has_login = any('login' in s or 'signin' in s or 'sign in' in s for s in screen_names)
        has_signup = any('signup' in s or 'register' in s or 'sign up' in s for s in screen_names)
        has_forgot_password = any('forgot' in s or 'reset' in s for s in screen_names)

        if has_login and not has_signup:
            issues.append(FlowIssue(
                type="missing_screen",
                severity="medium",
                screen="signup",
                description="Login screen exists but no signup screen",
                recommendation="Add signup/registration screen"
            ))

        if has_login and not has_forgot_password:
            issues.append(FlowIssue(
                type="missing_screen",
                severity="low",
                screen="forgot_password",
                description="Login screen exists but no password recovery",
                recommendation="Add forgot password / password reset screen"
            ))

        return issues

    def _check_navigation_consistency(self, screens: List[any]) -> List[FlowIssue]:
        """Check if navigation is consistent across screens"""
        issues = []

        # Check if there's a consistent way to get to home
        screen_names = {self._get_screen_name(s) for s in screens}
        has_home = any('home' in s or 'dashboard' in s or 'main' in s for s in screen_names)

        if has_home:
            # Count how many screens can reach home
            screens_to_home = 0
            for screen in screens:
                screen_name = self._get_screen_name(screen)
                targets = self._get_navigation_targets(screen)
                if any('home' in t or 'dashboard' in t for t in targets):
                    screens_to_home += 1

            if screens_to_home < len(screens) * 0.5:  # Less than 50% can reach home
                issues.append(FlowIssue(
                    type="broken_path",
                    severity="medium",
                    screen="multiple",
                    description="Many screens cannot navigate back to home",
                    recommendation="Add navigation to home from all major screens"
                ))

        return issues

    def _print_report(self, report: FlowReport):
        """Print flow analysis report"""
        print(f"\n   {'='*66}")
        print(f"   FLOW ANALYSIS REPORT")
        print(f"   {'='*66}")
        print(f"   Flow Complete: {'✅ YES' if report.flow_complete else '❌ NO'}")
        print(f"   Critical Paths Valid: {'✅ YES' if report.critical_paths_valid else '❌ NO'}")
        print(f"   Issues Found: {len(report.issues)}")

        if report.dead_ends:
            print(f"\n   Dead Ends ({len(report.dead_ends)}):")
            for screen in report.dead_ends[:5]:
                print(f"      • {screen}")

        if report.orphans:
            print(f"\n   Orphaned Screens ({len(report.orphans)}):")
            for screen in report.orphans[:5]:
                print(f"      • {screen}")

        if report.missing_screens:
            print(f"\n   Missing Critical Screens ({len(report.missing_screens)}):")
            for screen in report.missing_screens[:5]:
                print(f"      • {screen}")

        if report.issues:
            print(f"\n   Top Issues:")
            for issue in report.issues[:5]:
                print(f"      [{issue.severity.upper()}] {issue.description}")
                print(f"         → {issue.recommendation}")

        print(f"   {'='*66}\n")

    def generate_missing_screens(self, report: FlowReport) -> List[Dict]:
        """
        Generate recommendations for missing screens

        Returns:
            List of screen specifications to generate
        """
        recommendations = []

        for screen_name in report.missing_screens:
            recommendations.append({
                'name': screen_name.title(),
                'type': screen_name,
                'reason': 'Required for critical user flow',
                'priority': 'high'
            })

        return recommendations
