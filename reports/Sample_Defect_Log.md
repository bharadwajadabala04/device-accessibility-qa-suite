# Accessibility & Device QA Defect Log

**Build Under Test:** `v2.4.1-rc3`  
**QA Environment:** Chromium / Assistive Screen Reader Emulation & Keyboard Navigation Suite  

---

## DEF-001: Focus escapes Settings modal and fails to restore on dismissal
* **Severity:** High (Blocker for keyboard/switch-control users)
* **Priority:** P1
* **Status:** Open — Escalated to UI Engineering
* **Related Test Case:** `TC-ACC-03`
* **Steps to Reproduce:**
  1. Navigate to the main dashboard using keyboard `Tab` key.
  2. Activate the **Settings** button using `Enter`.
  3. Press `Tab` repeatedly past the last control inside the Settings modal.
  4. Press `Escape` to close the modal.
* **Expected Result:** Focus wraps back to the first interactive element inside the modal; pressing `Escape` closes the modal and returns focus to the **Settings** button.
* **Actual Result:** Focus moves behind the backdrop onto hidden background links; pressing `Escape` resets focus to the top of the `<body>` element.

---

## DEF-002: Truncated action button labels at 200% system font scaling
* **Severity:** Medium
* **Priority:** P2
* **Status:** Open
* **Related Test Case:** `TC-ACC-05`
* **Steps to Reproduce:**
  1. Enable 200% text zoom / Large Text accessibility setting.
  2. Open the **Account & Device Preferences** screen.
  3. Inspect the primary confirmation button at the bottom of the panel.
* **Expected Result:** Button container expands vertically so the full label (`"Save Accessibility Preferences"`) remains readable.
* **Actual Result:** Fixed container height clips the label to `"Save Accessib..."` with `overflow: hidden`.

---

## DEF-003: Unlabeled icon-only Mute toggle announced as generic "Button"
* **Severity:** High
* **Priority:** P1
* **Status:** Open
* **Related Test Case:** `TC-ACC-08`
* **Steps to Reproduce:**
  1. Start media playback with screen reader active.
  2. Navigate to the volume control icon next to the scrubber bar.
* **Expected Result:** Screen reader announces `"Mute audio, toggle button, not pressed"`.
* **Actual Result:** Screen reader announces `"Button"` due to missing `aria-label` and `aria-pressed` attributes.
