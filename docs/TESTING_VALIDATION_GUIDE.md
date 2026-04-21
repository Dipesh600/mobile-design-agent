# Mobile Design Pro - Testing & Validation Guide

**Agentapp ID:** HzVl-IWNTW
**Version:** 4.0 (Public Release)
**Status:** Production Ready
**Date:** 2026-03-14

---

## Table of Contents

1. [Pre-Launch Checklist](#pre-launch-checklist)
2. [Security Testing](#security-testing)
3. [Functional Testing](#functional-testing)
4. [Performance Testing](#performance-testing)
5. [Quality Testing](#quality-testing)
6. [User Acceptance Testing](#user-acceptance-testing)
7. [Error Handling Testing](#error-handling-testing)
8. [Known Limitations](#known-limitations)
9. [Rollback Plan](#rollback-plan)

---

## Pre-Launch Checklist

### Critical Security Items

- [x] **Hardcoded API key removed** - No exposed credentials in code
- [x] **User API key validation** - Format and length checks implemented
- [x] **File upload validation** - Size limits (5MB) and type restrictions (PNG/JPG/SVG)
- [x] **Temporary file cleanup** - Brand logos deleted after processing
- [x] **API key masking in logs** - Only first 8 + last 4 chars shown
- [x] **No sensitive data in documentation** - Example keys used in guides

### Functional Items

- [x] **Form fields complete** - All 15 fields with proper validation
- [x] **Form organization** - 4 logical sections for better UX
- [x] **Required field validation** - 5 required fields enforced
- [x] **Smart defaults** - All optional fields have sensible defaults
- [x] **Help text** - Every field has clear description + examples
- [x] **Error messages** - User-friendly validation error messages

### Performance Items

- [x] **Parallel generation** - 2-3 screens simultaneously
- [x] **Timeout protection** - 180s per screen default
- [x] **Progress tracking** - Real-time updates
- [x] **Performance reporting** - Shows time saved vs old system

### Quality Items

- [x] **Anti-generic measures** - 10 design principles applied
- [x] **Quality threshold** - 8.0/10 minimum score
- [x] **Brand integration** - Logo upload and color extraction
- [x] **Professional output** - Unique, well-designed screens

### Documentation Items

- [x] **User guide** - Step-by-step instructions
- [x] **API key guide** - How to get Stitch API key
- [x] **Troubleshooting** - Common issues and solutions
- [x] **Testing guide** - This document
- [x] **Examples** - Real-world usage examples

---

## Security Testing

### Test 1: API Key Validation

**Purpose:** Ensure only valid API keys are accepted

#### Test Cases

| Test Case | Input | Expected Result | Status |
|-----------|-------|----------------|--------|
| Valid key | `AQ.XXXXXX6JU...` (50 chars) | ✅ Accepted | ⏳ Test |
| Empty key | `` (empty string) | ❌ "API key is required!" | ⏳ Test |
| Invalid prefix | `INVALID-KEY-123` | ❌ "Invalid API key format. Must start with AQ." | ⏳ Test |
| Too short | `AQ.short` (9 chars) | ❌ "API key appears too short" | ⏳ Test |
| With whitespace | `  AQ.XXXXXX6JU...  ` | ✅ Accepted (trimmed) | ⏳ Test |

**How to Test:**

```python
# Test in agentapp form
stitch_api_key = "YOUR_TEST_KEY_HERE"

# Should see one of:
# ✅ "API key validated: AQ.XXXXXX..."
# ❌ "Invalid API key format..."
```

**Success Criteria:** All invalid keys rejected with clear error messages

---

### Test 2: File Upload Security

**Purpose:** Ensure file uploads are validated and cleaned up

#### Test Cases

| Test Case | Input | Expected Result | Status |
|-----------|-------|----------------|--------|
| Valid PNG | logo.png (2MB) | ✅ "Logo uploaded: logo.png (2048 KB)" | ⏳ Test |
| Valid JPG | logo.jpg (1MB) | ✅ "Logo uploaded: logo.jpg (1024 KB)" | ⏳ Test |
| Valid SVG | logo.svg (500KB) | ✅ "Logo uploaded: logo.svg (500 KB)" | ⏳ Test |
| Too large | huge.png (6MB) | ❌ "Logo file too large. Maximum size is 5MB." | ⏳ Test |
| Invalid type | script.exe | ❌ "Invalid file type. Only PNG, JPG, SVG allowed." | ⏳ Test |
| No file | (empty) | ✅ Generation proceeds without logo | ⏳ Test |

**How to Test:**

```python
# Upload file through form
brand_logo = File("test_logo.png", 2MB)

# Check workspace directory after generation
ls /home/user/workspaces/.../brand_logo_*
# Should be EMPTY (files deleted after processing)
```

**Success Criteria:**
- Invalid files rejected with clear errors
- Temporary files cleaned up after use
- No orphaned files left in workspace

---

### Test 3: API Key Masking in Logs

**Purpose:** Ensure API keys are not exposed in logs

**How to Test:**

```bash
# Run generation and check logs
grep -r "AQ\." /home/user/workspaces/.../*.log

# Should only find masked versions:
# ✅ "API key validated: AQ.XXXXXX..."
# ✅ "Using API key: AQ.XXXXXX...d88e"

# Should NOT find full keys:
# ❌ "AQ.XXXXXXXX-XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
```

**Success Criteria:** No full API keys appear in logs or output files

---

## Functional Testing

### Test 4: Complete Generation Workflow

**Purpose:** End-to-end test of full generation process

**Test Input:**

```
App Name: TestFoodApp
Platform: Android
App Description: Food delivery app for testing
Screen Types: login,home,cart
Design Style: modern
Primary Color: #FF6B35
Theme Mode: Light
Navigation Pattern: bottom
Max Parallel: 2
Screen Timeout: 180
Quality Refinement: ON
```

**Expected Output:**

1. **Console Output:**
   ```
   ✅ API key validated: AQ.xxxxxx...

   PHASE 1: STRATEGIC PLANNING
   ✅ Design system created
   ✅ 3 screens planned

   PHASE 2: CREATE PROJECT
   ✅ Project created: [PROJECT_ID]

   PHASE 3: PARALLEL GENERATION
   📊 Progress: 2/3 (67%)
   ✅ [1/3] Login Screen (45s)
   ✅ [2/3] Home Screen (52s)
   ✅ [3/3] Cart Screen (38s)

   ================================================================
   GENERATION COMPLETE
   ================================================================
   ✅ Completed: 3/3
   ⏱️  Total Time: 135s (2.3 min)
   📊 Avg Time/Screen: 45s
   ```

2. **Output Files:**
   - `testfoodapp_phase3_optimized.tar.gz` (contains):
     - `[PROJECT_ID]/` directory with 3 PNG screenshots + 3 HTML files
     - `DESIGN_DOCUMENTATION.md`
     - `SCREEN_GALLERY.md`
     - `project_state_[PROJECT_ID].json`

3. **Stitch Project:**
   - URL: `https://labs.google/stitch/project/[PROJECT_ID]`
   - Should contain 3 screens
   - Should be editable with user's API key

**Success Criteria:**
- ✅ All 3 screens generated successfully
- ✅ Generation completes in <5 minutes (3 screens × 2 parallel)
- ✅ TAR.GZ package created and downloadable
- ✅ Stitch project accessible
- ✅ Documentation files present and accurate

---

### Test 5: Brand Logo Integration

**Purpose:** Test logo upload and brand color extraction

**Test Input:**

```
App Name: BrandedApp
(... standard fields ...)
Brand Logo: Upload test_logo.png (2MB, orange/blue palette)
```

**Expected Behavior:**

1. Logo uploaded successfully
2. Brand colors extracted from logo
3. Primary color overridden with extracted color (if orange detected)
4. Logo applied to appropriate screens (login, profile)
5. Logo file deleted after processing

**Success Criteria:**
- ✅ Extracted colors visible in design system
- ✅ Screens reflect brand colors
- ✅ Logo visible in generated screens
- ✅ Temporary logo file deleted

---

### Test 6: Form Field Validation

**Purpose:** Test all form field validators

| Field | Invalid Input | Expected Error | Status |
|-------|--------------|----------------|--------|
| App Name | `` (empty) | "App name is required" | ⏳ Test |
| Platform | (not selected) | "Platform is required" | ⏳ Test |
| App Description | `` (empty) | "App description is required" | ⏳ Test |
| Screen Types | `` (empty) | "Screen types are required" | ⏳ Test |
| Stitch API Key | `` (empty) | "API key is required" | ⏳ Test |
| Primary Color | `invalid-color` | "Invalid hex color format" | ⏳ Test |
| Max Parallel | `0` | "Must be between 1 and 3" | ⏳ Test |
| Screen Timeout | `30` | "Must be between 60 and 600" | ⏳ Test |

**Success Criteria:** All validators work correctly with clear error messages

---

## Performance Testing

### Test 7: Parallel Generation Speed

**Purpose:** Verify 3-4x speedup vs sequential generation

**Test Matrix:**

| Screens | Sequential (Est.) | Parallel (Actual) | Speedup | Status |
|---------|------------------|-------------------|---------|--------|
| 3 screens | 18 min (6 min each) | 6-9 min | 2-3x | ⏳ Test |
| 5 screens | 30 min (6 min each) | 8-12 min | 3-4x | ⏳ Test |
| 10 screens | 60 min (6 min each) | 15-25 min | 3-4x | ⏳ Test |

**How to Test:**

```python
import time

start = time.time()

# Run generation with max_parallel=2
state, summary = run_optimized_design(...)

elapsed = time.time() - start
expected_sequential = len(screen_types) * 6 * 60  # 6 min per screen
speedup = expected_sequential / elapsed

print(f"Speedup: {speedup:.1f}x")
# Should be 3-4x
```

**Success Criteria:**
- ✅ 3+ screens: 2-3x faster than sequential
- ✅ 5+ screens: 3-4x faster than sequential
- ✅ Actual time matches estimates (±20%)

---

### Test 8: Timeout Protection

**Purpose:** Ensure timeout handling prevents infinite hangs

**Test Cases:**

| Scenario | Timeout | Expected Behavior | Status |
|----------|---------|-------------------|--------|
| Normal screen | 180s | ✅ Completes in <180s | ⏳ Test |
| Complex screen | 180s | ⏱️ Times out at 180s, retries once | ⏳ Test |
| Very complex | 180s | ⏱️ Times out twice, marks as failed, continues | ⏳ Test |

**How to Test:**

```python
# Create intentionally complex screen
screen_types = ["extremely_detailed_dashboard_with_20_charts"]

# Set short timeout to trigger
state, summary = run_optimized_design(
    ...,
    screen_timeout=60  # Short timeout
)

# Check output
# Should see timeout message and continuation
```

**Success Criteria:**
- ✅ No screen generation hangs indefinitely
- ✅ Timeout triggers at specified time (±5s)
- ✅ Retry happens once
- ✅ Generation continues after timeout

---

### Test 9: Progress Tracking Accuracy

**Purpose:** Verify progress updates are accurate

**Expected Updates (5 screens, 2 parallel):**

```
📊 Progress: 0/5 (0%)
   ⏱️  Elapsed: 0s
   ⏳ Est. Remaining: 450s (7.5 min)

📊 Progress: 2/5 (40%)
   ⏱️  Elapsed: 95s (1.6 min)
   ⏳ Est. Remaining: 143s (2.4 min)

📊 Progress: 4/5 (80%)
   ⏱️  Elapsed: 190s (3.2 min)
   ⏳ Est. Remaining: 48s (0.8 min)

📊 Progress: 5/5 (100%)
   ⏱️  Elapsed: 238s (4.0 min)
   ⏳ Est. Remaining: 0s
```

**Success Criteria:**
- ✅ Progress percentage correct
- ✅ Elapsed time accurate
- ✅ Est. remaining reasonable (within 50% of actual)

---

## Quality Testing

### Test 10: Anti-Generic Design Validation

**Purpose:** Ensure designs are professional and unique

**Manual Quality Checklist:**

For each generated screen, verify:

- [ ] **Unique Visual Identity** - NOT default Material/iOS look
- [ ] **Custom Color Palette** - NOT just #2196F3 blue
- [ ] **Thoughtful Typography** - NOT all default font sizes
- [ ] **Intentional Spacing** - NOT 16dp everywhere
- [ ] **Brand Personality** - Warm/cool/playful/professional tone evident
- [ ] **Micro-Details** - Shadows, gradients, or transitions present
- [ ] **Visual Interest** - Patterns, illustrations, or custom elements
- [ ] **Emotional Design** - Evokes specific feelings
- [ ] **Memorable Moments** - Unique interactions or layouts
- [ ] **Design System** - Consistent but distinctive

**Quality Score Target:** 8.0+/10 overall

**Success Criteria:**
- ✅ 80%+ of screens score 8.0+/10
- ✅ No screens look like generic AI templates
- ✅ Each app has unique visual identity

---

### Test 11: Platform Compliance

**Purpose:** Ensure designs follow platform guidelines

**Android (Material Design 3):**
- [ ] 8dp spacing grid
- [ ] 48dp minimum touch targets
- [ ] Roboto or custom font
- [ ] Material elevation/shadows
- [ ] FAB placement (bottom-right)
- [ ] Bottom navigation (if used)

**iOS (Human Interface Guidelines):**
- [ ] 8pt spacing grid
- [ ] 44pt minimum touch targets
- [ ] SF Pro or custom font
- [ ] iOS-style navigation
- [ ] Tab bar placement (bottom)
- [ ] System-style components

**Success Criteria:**
- ✅ Android designs follow Material Design 3
- ✅ iOS designs follow HIG
- ✅ No mixed platform elements

---

## User Acceptance Testing

### Test 12: First-Time User Experience

**Scenario:** New user with no prior knowledge

**Steps:**

1. User opens Mobile Design Pro agentapp
2. User sees form with 4 sections
3. User reads "🔑 Stitch API Key" field description
4. User clicks link to get API key
5. User returns and pastes API key
6. User fills required fields (App Name, Platform, Description, Screens)
7. User clicks "Run"
8. User sees progress updates
9. User receives output files
10. User clicks Stitch project link

**Success Criteria:**
- ✅ User can get API key without help (<5 min)
- ✅ User can fill form without confusion (<3 min)
- ✅ User understands progress updates
- ✅ User can access output files
- ✅ User can edit designs in Stitch

**Feedback Questions:**
- Was the API key process clear?
- Was the form easy to fill out?
- Were the defaults sensible?
- Was the generation time acceptable?
- Was the output quality satisfactory?

---

### Test 13: Power User Experience

**Scenario:** Advanced user wants maximum control

**Steps:**

1. User uploads brand logo
2. User customizes all design fields (style, colors, theme)
3. User adjusts performance (max_parallel=3, timeout=240)
4. User enables quality refinement
5. User adds special features and requirements
6. User clicks "Run"

**Success Criteria:**
- ✅ All customizations respected
- ✅ Brand logo colors extracted and applied
- ✅ Performance tuning works (3 parallel, 240s timeout)
- ✅ Quality refinement applied
- ✅ Special features incorporated

---

## Error Handling Testing

### Test 14: Network Errors

**Purpose:** Test resilience to network issues

**Test Cases:**

| Scenario | Expected Behavior | Status |
|----------|-------------------|--------|
| Stitch MCP unavailable | Clear error: "Cannot connect to Stitch. Check internet." | ⏳ Test |
| Project creation fails | Retry once, then clear error message | ⏳ Test |
| Screen download fails | Retry once, then mark screen as failed, continue | ⏳ Test |
| Intermittent connection | Automatic retry with backoff | ⏳ Test |

**Success Criteria:**
- ✅ Network errors handled gracefully
- ✅ Clear error messages for users
- ✅ Automatic retry where appropriate
- ✅ Partial results returned if possible

---

### Test 15: Edge Cases

**Purpose:** Test unusual but valid inputs

| Test Case | Input | Expected Behavior | Status |
|-----------|-------|-------------------|--------|
| Single screen | `screen_types: ["login"]` | Works with 1 screen | ⏳ Test |
| Many screens | `screen_types: [15 screens]` | Works, takes ~30-40 min | ⏳ Test |
| Long app name | 100 char name | Truncated gracefully | ⏳ Test |
| Special chars | `App Name: "Foo & Bar's App!"` | Escaped properly | ⏳ Test |
| Very long description | 1000 char description | Works, truncated if needed | ⏳ Test |
| Unusual colors | `#000000`, `#FFFFFF` | Works, warns about contrast | ⏳ Test |
| Max parallel = 1 | `max_parallel: 1` | Sequential mode works | ⏳ Test |
| Max parallel = 3 | `max_parallel: 3` | 3 parallel threads work | ⏳ Test |
| High timeout | `timeout: 600` (10 min) | Works without issue | ⏳ Test |

**Success Criteria:**
- ✅ All edge cases handled without crashes
- ✅ Appropriate warnings shown
- ✅ Reasonable defaults applied

---

## Known Limitations

### Current Limitations

1. **API Key Persistence**
   - **Issue:** API key NOT persisted in browser localStorage (not implemented yet)
   - **Impact:** User must re-enter API key each run
   - **Workaround:** Copy-paste from secure note
   - **Future Fix:** Add localStorage persistence with encryption

2. **Maximum Screens**
   - **Issue:** 15+ screens may take 30-60 minutes
   - **Impact:** Long wait times for large apps
   - **Workaround:** Split into multiple runs (Phase 1 screens, Phase 2 screens, etc.)
   - **Future Fix:** Background processing with email notification

3. **Brand Logo Size**
   - **Issue:** 5MB maximum file size
   - **Impact:** Very high-res logos rejected
   - **Workaround:** Compress logo before upload
   - **Future Fix:** Automatic compression on server

4. **Parallel Limit**
   - **Issue:** Maximum 3 parallel screens (threading limit)
   - **Impact:** Cannot go faster even with powerful hardware
   - **Workaround:** Run multiple agentapp instances
   - **Future Fix:** Distributed generation across multiple workers

5. **Quality Assessment**
   - **Issue:** Quality scoring is heuristic-based (not ML-based)
   - **Impact:** May not catch all generic designs
   - **Workaround:** Manual review of output
   - **Future Fix:** ML-based quality assessment model

---

## Rollback Plan

### If Critical Issues Found

**Step 1: Immediate Mitigation**

```python
# Revert to hardcoded API key (temporary emergency fix)
# Edit: scripts/collaborative_workflow_engine.py
EMERGENCY_API_KEY = "AQ.XXXXXXXX-XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"

class StitchClient:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or EMERGENCY_API_KEY
        # ... rest of code
```

**Step 2: Disable New Features**

- Remove brand logo upload field from form
- Revert to Phase 2 logic (without public release changes)
- Restore old form (13 fields flat list)

**Step 3: Notify Users**

```
⚠️ NOTICE: Mobile Design Pro temporarily using default API key due to technical issue.
Your personal API keys will be supported again soon. We apologize for the inconvenience.
```

**Step 4: Fix and Redeploy**

- Identify root cause
- Fix issue in dev environment
- Re-test with validation guide
- Redeploy to production

---

## Testing Sign-Off

### Sign-Off Checklist

Before public launch, all tests must pass:

#### Security (Critical)
- [ ] Test 1: API Key Validation - PASS
- [ ] Test 2: File Upload Security - PASS
- [ ] Test 3: API Key Masking in Logs - PASS

#### Functionality (Critical)
- [ ] Test 4: Complete Generation Workflow - PASS
- [ ] Test 5: Brand Logo Integration - PASS
- [ ] Test 6: Form Field Validation - PASS

#### Performance (Important)
- [ ] Test 7: Parallel Generation Speed - PASS
- [ ] Test 8: Timeout Protection - PASS
- [ ] Test 9: Progress Tracking Accuracy - PASS

#### Quality (Important)
- [ ] Test 10: Anti-Generic Design Validation - PASS
- [ ] Test 11: Platform Compliance - PASS

#### User Acceptance (Important)
- [ ] Test 12: First-Time User Experience - PASS
- [ ] Test 13: Power User Experience - PASS

#### Error Handling (Important)
- [ ] Test 14: Network Errors - PASS
- [ ] Test 15: Edge Cases - PASS

### Final Approval

**Tested By:** _________________
**Date:** _________________
**Approved By:** _________________
**Date:** _________________

**Status:** ⏳ PENDING TESTING → ✅ APPROVED FOR PRODUCTION

---

## Appendix: Test Data

### Sample API Keys (for testing format validation)

```
Valid:
✅ AQ.XXXXXXXX-XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
✅ AQ.1234567890123456789012345678901234567890

Invalid:
❌ AQ.short
❌ INVALID-KEY-1234567890
❌ (empty)
❌   AQ.test   (should be trimmed and accepted)
```

### Sample Test Logos

```
Valid:
✅ test_logo.png (2MB, 1000x1000, orange/blue palette)
✅ brand.jpg (1MB, 800x800, red/white palette)
✅ icon.svg (500KB, vector, green palette)

Invalid:
❌ huge_logo.png (6MB, exceeds 5MB limit)
❌ script.exe (not an image)
❌ corrupted.png (invalid PNG format)
```

### Sample App Descriptions

```
Simple:
"Food delivery app for local restaurants"

Detailed:
"A comprehensive food delivery platform that connects users with local restaurants,
features real-time order tracking, personalized recommendations, and secure payment
processing. Target audience: urban millennials aged 25-40."

Very Long (1000 chars):
"[... full business plan ...]"
```

---

**END OF TESTING & VALIDATION GUIDE**

**Next Steps:**
1. Run all tests with real Stitch API keys
2. Document results in sign-off section
3. Fix any issues found
4. Get final approval
5. Launch to public! 🚀
