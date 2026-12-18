# Decibel Meter

Ad-free browser sound level meter, persistent on Andrew's NUC behind Tailscale Serve HTTPS (tailnet-only port 8458, local 127.0.0.1:8108). Web Audio API, nothing recorded or uploaded.

- 0-40 dB dial and timeline scale, so quiet rooms read below 20 dB instead of pinning at a floor; digital readout and stats can read above scale.
- Auto-calibrated fixed reference, no manual calibration controls.
- Timeline pauses while the microphone is off and resumes where it left off.
- Desktop and landscape screens get an analog chronometer clock (sweep second hand, chrono minute/second subdials, start/stop/reset) beside the meter; portrait phones show the meter only.
- A/C weighting toggle, min/average (Leq)/peak, 60-second history or frequency spectrum graph, microphone picker, light/dark follows system.

Version: see `VERSION`.
- Timeline x-axis in seconds (-60s to now), 30 minutes of history retained: drag/swipe/wheel to scroll back while live data keeps appending; swipe to the end or tap Live to relock autoscroll. Pausing the mic freezes the timeline; resuming continues where it left off.

## Files

- `server.py` — Python service (serves the page)
- `index.html` — single-page Web Audio meter UI
- `decibel-meter.initd` — OpenRC service definition (installed at `/etc/init.d/decibel-meter` on the NUC)
- `VERSION` — version tracker

Runtime logs (`server.log`, `server-error.log`) and dated `.bak-*` files stay on the NUC only. Code scanned for embedded credentials Dec 5, 2026: none found; the service uses no API keys or tokens. This repo is canonical as of Dec 14, 2026 (local NUC history, initd preserved from the earlier audited snapshot).

## Changelog
- v1.2.7 (Dec 17, 2026): listens for the Service Launcher's launcher-service-exit message and stops the mic immediately, marking any pending getUserMedia unwanted so a late grant is discarded; paired with launcher v1.0.33 destroying the iframe on exit, which cancels the pending permission prompt instead of leaving it as an artifact over the launcher home.
- v1.2.6 (Dec 17, 2026): leaving the meter stops the microphone automatically -- pagehide (exit/close, incl. launcher teardown) and tab/app backgrounding both stop the stream and pause the timeline; a permission grant that resolves after exit is discarded instead of going live off-screen. Returning shows Enable Microphone; nothing restarts or prompts on its own.
- v1.2.5 (Dec 17, 2026): the "Microphone Off" status pill is display-only. A global any-tap listener used to start the mic (and fire the permission prompt) when tapping the pill -- or anywhere else; now only the Enable Microphone button (or Retry microphone after an error) prompts, and the pill ignores taps entirely.
- v1.2.4 (Dec 17, 2026): scale shrunk again to 40 dB (0–40 range) after live library readings sat near the bottom of the 0–50 dial; timeline, warning colors, and zone thresholds rescaled with it, while digital/stats still read above scale.
- v1.2.3 (Dec 17, 2026): scale capped at 50 dB (0–50 range) for a more readable quiet-room dial; digital/stats still read above scale.
- v1.2.2 (Dec 17, 2026): dial and timeline now start at 0 dB instead of 20 dB, and the measurement floor is unclamped to 0 — a quiet library no longer sits pinned at exactly 20.0. Labels stay every 10 dB for readability.
- v1.2.1 (Dec 15, 2026): status contrast + truthful mic pill. Zone levels (Quiet/Normal/Lively/Above scale, plus Off/No Signal) are theme-aware classes — deep text on a pale tint in light mode instead of pale-on-pale — and the mic pill is semantic (white-on-deep-green live, dark-on-amber warn, white-on-red error). One `setMicState` owner plus an AudioContext `onstatechange` sync and per-frame live re-assertion, so "Tap to Resume Audio" / "Mic Silent" clear the moment audio is actually running again.
- v1.2.0 (Dec 15, 2026): Service Launcher hub redesign — embedded top padding clears the Awake/X overlay, page is its own momentum scroll container, phone controls centered on one line, prominent Enable Microphone button, and an honest mic error flow (error named, Retry microphone button, open-directly fallback) replacing the old "tapping will never start it" dead end. Regression tests in `test_decibel_meter.py`.
