#!/usr/bin/env python3
"""
Accessibility Validator
Ensures WCAG AA/AAA compliance for mobile designs
"""

from typing import Dict, List, Tuple
from dataclasses import dataclass
import re
import colorsys

@dataclass
class AccessibilityIssue:
    """Single accessibility issue"""
    severity: str  # critical, high, medium, low
    category: str  # contrast, touch_target, text_size, semantic, etc.
    description: str
    wcag_criterion: str  # e.g., "1.4.3 Contrast (Minimum)"
    recommendation: str

@dataclass
class AccessibilityReport:
    """Complete accessibility assessment"""
    wcag_level: str  # AAA, AA, A, FAIL
    score: float  # 0-10
    issues: List[AccessibilityIssue]
    passed_criteria: List[str]
    failed_criteria: List[str]

class AccessibilityValidator:
    """
    Validates designs against WCAG 2.1 AA/AAA standards
    """

    # WCAG contrast ratios
    CONTRAST_AA_NORMAL = 4.5
    CONTRAST_AA_LARGE = 3.0
    CONTRAST_AAA_NORMAL = 7.0
    CONTRAST_AAA_LARGE = 4.5

    # Touch target sizes (iOS: 44pt, Android: 48dp)
    MIN_TOUCH_TARGET_IOS = 44
    MIN_TOUCH_TARGET_ANDROID = 48

    # Minimum text sizes
    MIN_TEXT_SIZE = 16  # pixels

    def __init__(self, platform="android"):
        self.platform = platform
        self.min_touch_target = (
            self.MIN_TOUCH_TARGET_IOS if platform == "ios"
            else self.MIN_TOUCH_TARGET_ANDROID
        )

    def validate(self, screen_html: str, screen_metadata: Dict = None) -> AccessibilityReport:
        """
        Validate a screen for accessibility

        Args:
            screen_html: HTML content of the screen
            screen_metadata: Additional metadata about the screen

        Returns:
            AccessibilityReport with all issues and score
        """
        print(f"\n♿ Running accessibility validation...")

        issues = []
        passed_criteria = []
        failed_criteria = []

        # 1. Color Contrast (WCAG 1.4.3, 1.4.6)
        contrast_issues = self._check_color_contrast(screen_html)
        if contrast_issues:
            issues.extend(contrast_issues)
            failed_criteria.append("1.4.3 Contrast (Minimum)")
        else:
            passed_criteria.append("1.4.3 Contrast (Minimum)")

        # 2. Touch Target Size (WCAG 2.5.5)
        touch_issues = self._check_touch_targets(screen_html)
        if touch_issues:
            issues.extend(touch_issues)
            failed_criteria.append("2.5.5 Target Size")
        else:
            passed_criteria.append("2.5.5 Target Size")

        # 3. Text Size (WCAG 1.4.4)
        text_issues = self._check_text_size(screen_html)
        if text_issues:
            issues.extend(text_issues)
            failed_criteria.append("1.4.4 Resize Text")
        else:
            passed_criteria.append("1.4.4 Resize Text")

        # 4. Semantic Structure (WCAG 1.3.1)
        semantic_issues = self._check_semantic_structure(screen_html)
        if semantic_issues:
            issues.extend(semantic_issues)
            failed_criteria.append("1.3.1 Info and Relationships")
        else:
            passed_criteria.append("1.3.1 Info and Relationships")

        # 5. Alt Text for Images (WCAG 1.1.1)
        alt_text_issues = self._check_alt_text(screen_html)
        if alt_text_issues:
            issues.extend(alt_text_issues)
            failed_criteria.append("1.1.1 Non-text Content")
        else:
            passed_criteria.append("1.1.1 Non-text Content")

        # Determine WCAG level
        critical_issues = [i for i in issues if i.severity == "critical"]
        high_issues = [i for i in issues if i.severity == "high"]

        if critical_issues:
            wcag_level = "FAIL"
        elif high_issues:
            wcag_level = "A"
        elif len(issues) <= 2:
            wcag_level = "AAA"
        else:
            wcag_level = "AA"

        # Calculate score (10 = perfect, 0 = many issues)
        score = max(0, 10 - (
            len(critical_issues) * 2.0 +
            len(high_issues) * 1.0 +
            len([i for i in issues if i.severity == "medium"]) * 0.5 +
            len([i for i in issues if i.severity == "low"]) * 0.2
        ))

        report = AccessibilityReport(
            wcag_level=wcag_level,
            score=score,
            issues=issues,
            passed_criteria=passed_criteria,
            failed_criteria=failed_criteria
        )

        self._print_report(report)

        return report

    def _check_color_contrast(self, html: str) -> List[AccessibilityIssue]:
        """Check color contrast ratios"""
        issues = []

        # In a real implementation, this would parse the HTML/CSS
        # and calculate actual contrast ratios between text and backgrounds
        # For now, we'll do heuristic checks

        # Check for common low-contrast patterns
        low_contrast_patterns = [
            (r'color:\s*#[a-fA-F0-9]{6};\s*background:\s*#[a-fA-F0-9]{6}', 'Text may have insufficient contrast with background'),
            (r'opacity:\s*0\.[1-4]', 'Low opacity may cause contrast issues'),
        ]

        for pattern, description in low_contrast_patterns:
            if re.search(pattern, html):
                issues.append(AccessibilityIssue(
                    severity="high",
                    category="contrast",
                    description=description,
                    wcag_criterion="1.4.3 Contrast (Minimum)",
                    recommendation=f"Ensure text has minimum {self.CONTRAST_AA_NORMAL}:1 contrast ratio (AA) or {self.CONTRAST_AAA_NORMAL}:1 (AAA)"
                ))

        return issues

    def _check_touch_targets(self, html: str) -> List[AccessibilityIssue]:
        """Check touch target sizes"""
        issues = []

        # Check for small buttons/interactive elements
        small_button_patterns = [
            r'width:\s*[1-3]?[0-9]px',  # Width < 40px
            r'height:\s*[1-3]?[0-9]px',  # Height < 40px
            r'font-size:\s*[0-9]px',  # Very small text in buttons
        ]

        for pattern in small_button_patterns:
            if re.search(pattern, html):
                issues.append(AccessibilityIssue(
                    severity="high",
                    category="touch_target",
                    description=f"Interactive elements may be smaller than {self.min_touch_target}px minimum",
                    wcag_criterion="2.5.5 Target Size",
                    recommendation=f"Ensure all touch targets are at least {self.min_touch_target}x{self.min_touch_target}px"
                ))
                break  # Only report once

        return issues

    def _check_text_size(self, html: str) -> List[AccessibilityIssue]:
        """Check text readability"""
        issues = []

        # Check for very small text
        small_text_pattern = r'font-size:\s*([0-9]{1,2})px'
        matches = re.findall(small_text_pattern, html)

        for size_str in matches:
            size = int(size_str)
            if size < self.MIN_TEXT_SIZE:
                issues.append(AccessibilityIssue(
                    severity="medium",
                    category="text_size",
                    description=f"Text size {size}px is below recommended minimum of {self.MIN_TEXT_SIZE}px",
                    wcag_criterion="1.4.4 Resize Text",
                    recommendation=f"Use minimum {self.MIN_TEXT_SIZE}px for body text, 14px for captions (if necessary)"
                ))
                break  # Only report once

        return issues

    def _check_semantic_structure(self, html: str) -> List[AccessibilityIssue]:
        """Check for proper semantic HTML structure"""
        issues = []

        # Check for heading hierarchy
        if '<h1' in html:
            # Check if h2 comes before h1 (bad hierarchy)
            h1_pos = html.find('<h1')
            h2_pos = html.find('<h2')
            if h2_pos != -1 and h2_pos < h1_pos:
                issues.append(AccessibilityIssue(
                    severity="medium",
                    category="semantic",
                    description="Heading hierarchy violation (h2 before h1)",
                    wcag_criterion="1.3.1 Info and Relationships",
                    recommendation="Use proper heading hierarchy: h1 → h2 → h3"
                ))

        # Check for use of divs instead of semantic elements
        if html.count('<div') > 10 and '<nav' not in html and '<header' not in html:
            issues.append(AccessibilityIssue(
                severity="low",
                category="semantic",
                description="May be using divs instead of semantic HTML",
                wcag_criterion="1.3.1 Info and Relationships",
                recommendation="Use semantic HTML: <nav>, <header>, <main>, <article>, etc."
            ))

        return issues

    def _check_alt_text(self, html: str) -> List[AccessibilityIssue]:
        """Check for alt text on images"""
        issues = []

        # Find all img tags
        img_tags = re.findall(r'<img[^>]*>', html)

        missing_alt = 0
        for img_tag in img_tags:
            if 'alt=' not in img_tag and 'alt =' not in img_tag:
                missing_alt += 1

        if missing_alt > 0:
            issues.append(AccessibilityIssue(
                severity="critical",
                category="alt_text",
                description=f"{missing_alt} image(s) missing alt text",
                wcag_criterion="1.1.1 Non-text Content",
                recommendation="Add descriptive alt text to all images, or alt=\"\" for decorative images"
            ))

        return issues

    def _print_report(self, report: AccessibilityReport):
        """Print accessibility report"""
        print(f"\n   {'='*66}")
        print(f"   ACCESSIBILITY REPORT")
        print(f"   {'='*66}")
        print(f"   WCAG Level: {report.wcag_level}")
        print(f"   Score: {report.score:.1f}/10")
        print(f"   Issues Found: {len(report.issues)}")

        if report.issues:
            print(f"\n   Issues by Severity:")
            for severity in ["critical", "high", "medium", "low"]:
                count = sum(1 for i in report.issues if i.severity == severity)
                if count > 0:
                    print(f"      {severity.capitalize()}: {count}")

            print(f"\n   Top Issues:")
            for issue in report.issues[:5]:
                print(f"      [{issue.severity.upper()}] {issue.description}")
                print(f"         → {issue.recommendation}")

        if report.passed_criteria:
            print(f"\n   ✅ Passed Criteria: {len(report.passed_criteria)}")
            for criterion in report.passed_criteria[:3]:
                print(f"      • {criterion}")

        print(f"   {'='*66}\n")

    def generate_fixes(self, report: AccessibilityReport) -> List[str]:
        """
        Generate specific fixes for accessibility issues

        Returns:
            List of actionable fix instructions
        """
        fixes = []

        for issue in report.issues:
            if issue.category == "contrast":
                fixes.append("Increase color contrast: Use darker text on light backgrounds or vice versa")

            elif issue.category == "touch_target":
                fixes.append(f"Increase touch target sizes to minimum {self.min_touch_target}x{self.min_touch_target}px")

            elif issue.category == "text_size":
                fixes.append(f"Increase body text to minimum {self.MIN_TEXT_SIZE}px")

            elif issue.category == "alt_text":
                fixes.append("Add descriptive alt text to all images")

            elif issue.category == "semantic":
                fixes.append("Use proper semantic HTML structure with correct heading hierarchy")

        return list(set(fixes))  # Remove duplicates
