# Standard Operating Procedure (SOP): Device & Assistive Interface Test Plan

**Target Scope:** Smart Media / Voice-Enabled Companion Interface & Web Control Portal  
**Compliance Baseline:** WCAG 2.1 Level AA & Assistive Technology Usability Guidelines  

## Test Execution Matrix

| Test ID | Module | Test Scenario | Preconditions | Execution Steps | Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-ACC-01** | Screen Reader | Primary navigation announcement | Screen reader (VoiceView / NVDA) enabled on home screen | 1. Focus on top navigation bar.<br>2. Swipe/Tab sequentially through all menu items. | Each item announces its visible label, role (e.g., button, tab), and current selection state without skipping. | Pass |
| **TC-ACC-02** | Keyboard / D-Pad | Logical focus traversal order | External keyboard or D-Pad paired; default view loaded | 1. Press `Tab` / `Arrow Down` repeatedly from header to footer.<br>2. Observe visual focus ring. | Focus moves in predictable top-to-bottom, left-to-right reading order with a high-contrast focus indicator. | Pass |
| **TC-ACC-03** | Keyboard / D-Pad | Modal dialog focus trap & escape | Settings modal open on screen | 1. Navigate inside modal controls.<br>2. Press `Escape` or Back button. | Focus stays contained inside open modal until dismissed; dismissing returns focus to the triggering button. | Fail (See DEF-001) |
| **TC-ACC-04** | Media & Audio | Closed caption synchronization | Video playback active; Captions set to ON | 1. Play sample media with spoken dialogue.<br>2. Pause, seek forward 30s, and resume. | Captions render within 500ms of audio, remain synchronized after seek, and do not overlap player controls. | Pass |
| **TC-ACC-05** | Visual Display | High-contrast & 200% text scaling | High-contrast mode ON; font scale set to 200% | 1. Open main content feed and settings menu.<br>2. Inspect button labels and status banners. | Text remains legible without clipping, overlapping, or horizontal scrolling; contrast ratio meets >= 4.5:1. | Fail (See DEF-002) |
| **TC-ACC-06** | Voice / TTS | Audio feedback on invalid input | Voice feedback enabled; search/login form active | 1. Submit empty required field.<br>2. Listen for audio/screen-reader alert. | Error message is announced immediately via live region (`aria-live="assertive"`) and focus moves to invalid field. | Pass |
| **TC-ACC-07** | Error Recovery | Offline fallback announcement | Device connected to Wi-Fi; media catalog open | 1. Disable network connection.<br>2. Attempt to load a media item. | Clear offline banner appears and is read aloud automatically; retry button is keyboard-focusable. | Pass |
| **TC-ACC-08** | Form Controls | Accessible labels on icon-only buttons | Main player screen loaded | 1. Inspect Play, Pause, Mute, and Settings icon buttons using accessibility tree. | Every icon-only control exposes a descriptive accessible name (e.g., `"Mute audio"`, not `"button"`). | Fail (See DEF-003) |
