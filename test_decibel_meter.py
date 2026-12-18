import pathlib
import unittest

ROOT = pathlib.Path(__file__).parent
HTML = (ROOT / "index.html").read_text()

class HubRedesignTests(unittest.TestCase):
    def test_own_scroll_container(self):
        self.assertIn("overflow-y: auto", HTML)
        self.assertIn("-webkit-overflow-scrolling: touch", HTML)
        self.assertIn("overscroll-behavior: contain", HTML)
        self.assertIn("touch-action: pan-y", HTML)

    def test_embedded_clears_launcher_overlay(self):
        self.assertIn("window.self !== window.top", HTML)
        self.assertIn("calc(env(safe-area-inset-top) + 76px)", HTML)

    def test_phone_controls_one_centered_line(self):
        self.assertIn("@media (max-width: 640px)", HTML)
        self.assertIn(".controls { flex-wrap: nowrap; justify-content: center;", HTML)

    def test_mic_error_flow_is_honest(self):
        self.assertNotIn("tapping will never start it", HTML)
        self.assertIn("Retry microphone", HTML)
        self.assertIn("Open Decibel Meter directly", HTML)
        for name in ("NotAllowedError", "NotFoundError", "NotReadableError"):
            self.assertIn(name, HTML)

    def test_version_tracker(self):
        self.assertEqual((ROOT / "VERSION").read_text().strip(), "1.2.7")

class StatusContrastTests(unittest.TestCase):
    def test_zone_levels_theme_aware(self):
        for css in (".zone-pill.zone-quiet { background: #dcfce7; color: #14532d;",
                    ".zone-pill.zone-normal { background: #e0f2fe; color: #075985;",
                    ".zone-pill.zone-lively { background: #fef3c7; color: #92400e;",
                    ".zone-pill.zone-above { background: #fee2e2; color: #991b1b;"):
            self.assertIn(css, HTML)
        self.assertNotIn("zb.style.background", HTML)
        self.assertIn("function setZone(label, cls)", HTML)

    def test_mic_pill_semantic_and_truthful(self):
        for css in ("#micState.status-live", "#micState.status-warn", "#micState.status-error"):
            self.assertIn(css, HTML)
        self.assertIn("function setMicState(label, kind)", HTML)
        self.assertIn("audioCtx.onstatechange", HTML)
        self.assertIn("setMicState('Stop Monitoring', 'live');", HTML)
        self.assertNotIn("$('micState').textContent =", HTML)

class ZeroFloorTests(unittest.TestCase):
    def test_dial_starts_at_zero(self):
        self.assertIn("const MIN_DB = 0;", HTML)
        self.assertIn("const MAX_DB = 40;", HTML)
        self.assertIn("[0, 10, 20, 30, 40]", HTML)
        self.assertNotIn("const MIN_DB = 20;", HTML)
        self.assertIn("Above 40 dB Scale", HTML)
        self.assertNotIn("0–50 dB scale", HTML)

class MicPromptGateTests(unittest.TestCase):
    def test_status_pill_not_tappable(self):
        # "Microphone Off" is display-only; only Enable prompts.
        self.assertIn("pointer-events: none;", HTML)
        self.assertNotIn("window.addEventListener('pointerdown', unlock", HTML)
        self.assertIn("$('micState').onclick", HTML)
        self.assertIn("$('permRetry').onclick = unlock;", HTML)

class ExitStopsMicTests(unittest.TestCase):
    def test_exit_stops_mic(self):
        self.assertIn("window.addEventListener('pagehide', stopMic);", HTML)
        self.assertIn("document.addEventListener('visibilitychange'", HTML)
        self.assertIn("if (document.hidden) stopMic();", HTML)
        # A grant resolving after exit is dropped, not gone live.
        self.assertIn("if (!micWanted || document.hidden)", HTML)
        self.assertIn("launcher-service-exit", HTML)

if __name__ == "__main__":
    unittest.main()
