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
        self.assertEqual((ROOT / "VERSION").read_text().strip(), "1.2.0")

if __name__ == "__main__":
    unittest.main()
