---
name: sim-test
description: Launch and test iOS Simulators and Android Emulators (local or remote Mac hosts), execute automated UI navigation, capture screenshots, and audit cross-screen rendering. Trigger with /sim-test, sim test, test ios, or test android.
---

# Mobile Simulator QA & Rendering Auditor (iOS & Android)

Execute automated mobile testing, simulator/emulator lifecycle management, and platform-specific visual defect auditing across iOS Simulators and Android Emulators.

## Ownership and boundaries

- **Host Device Tools First:** When the host provides native device automation tools (such as `device_list`, `device_open`, `agent-device`, and `device_screenshot`), use them for app launch/relaunch, deep links, taps, text entry, alerts, screenshots, and recordings so the user can follow along live. Use `xcrun simctl`, `adb`, and SSH only for builds, installs, code sync, Metro/port forwards, logs, test runners, and operations the device adapter does not support—or when no host device adapter is available.
- **Non-Interactive Execution:** Run all CLI, SDK, and device commands non-interactively with bounded boot waits.
- **Instance Hygiene:** Probe active simulators/emulators (`device_list`, `xcrun simctl list devices booted`, `adb devices`) before launching new instances; avoid duplicate boots or killing unrelated user sessions.
- **Platform Rendering Vigilance:** Explicitly audit for mobile defects:
  - **iOS:** SafeArea / Dynamic Island / notch / home-indicator overlap, keyboard avoidance, modal sheet detent clipping, and dark-mode contrast.
  - **Android:** Activity window punch-through (native background showing through transparent containers), single-line `TextInput`/`EditText` horizontal auto-scroll or leading-character truncation, elevation/shadow grounding (elevated views missing explicit background colors), and gesture-bar/tab-bar occlusion.
- Resolve optional account/vault references through the [context guide](../docs/context.md#runtime-and-account-adapters); a personal credentials file is not required.

## Inputs and handoffs

- Project manifests (`app.json`, `app.config.*`, `package.json`, `Info.plist`, `AndroidManifest.xml`) across Expo, bare React Native, Flutter, Swift/Xcode, or native Android.
- Discover SDKs and hosts dynamically (`PATH`, `ANDROID_HOME`/`ANDROID_SDK_ROOT`, local Xcode, or configured remote Mac host). Report missing platforms/SDKs clearly instead of assuming they exist.
- Output: Verified UI traversal results, redacted screenshots, and targeted source fixes.

## Approach

1. **Device Readiness:**
   - Check available targets via host `device_list` first; fall back to `xcrun simctl list devices` (iOS) or `adb devices` / AVD listing (Android) when no host device tool exists.
   - Boot only the requested target if none is running, verify boot completion (`sys.boot_completed` on Android or `Booted` state on iOS), and bind explicitly to the target ID.
2. **Build & Launch Application:**
   - For Expo/React Native, verify the bundler is running (via `/devserver`) and ensure port forwards or reachable host URLs are configured.
   - Install/build via native tooling (`xcodebuild`/`simctl install`, `gradle`/`adb install`, or `expo run:*`) when needed, then launch or deep-link the app through the active device adapter.
3. **UI Hierarchy & Permissions:**
   - Inspect accessibility/UI trees before interacting; prefer semantic accessibility locators over raw coordinates.
   - When coordinate input is required, query logical/physical dimensions first (`adb shell wm size` / `wm density` or simulator screen bounds). Clear or grant OS permission dialogs cleanly.
4. **Interactive Traversal:**
   - Exercise core user journeys: taps, text entry, scrolling, tab switches, modal/bottom-sheet gestures, back/home navigation, and deep links.
5. **Visual Inspection:**
   - Capture screenshots at key states and inspect for SafeArea/notch overlap, clipping, overflow, transparency punch-through, elevation artifacts, and touch-target alignment.
6. **Remediation & Validation:**
   - Apply targeted fixes to source files, confirm hot reload or rebuild on the simulator/emulator, re-capture screenshots to verify defect removal, and run `/verify`. Remove temporary capture artifacts when finished.

## Recovery and completion

- If Metro disconnects or native/worklet crashes occur, inspect device logs (`adb logcat`, `simctl spawn booted log stream`), restart the bundler or rebuild if needed, and re-verify the failing flow.

Report back concisely to the user.
