"""Budget and patch guard tests. No OpenAI requests are made."""
import contextlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


def load(filename):
    spec = importlib.util.spec_from_file_location(filename, Path(__file__).with_name(filename))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


budget_module = load("codex-budget.py")
patch_module = load("check-codex-patch.py")


class BudgetTests(unittest.TestCase):
    def test_limits_and_preserves_sse(self):
        budget = budget_module.Budget()
        request = json.dumps({
            "model": budget_module.MODEL, "max_output_tokens": 10_000,
            "input": "test", "stream": True, "store": True, "service_tier": "priority",
        }).encode()
        for _ in range(budget_module.MAX_CALLS):
            body = json.loads(budget.request(request))
            self.assertEqual(body["max_output_tokens"], budget_module.MAX_OUTPUT_TOKENS)
            self.assertTrue(body["stream"])
            self.assertFalse(body["store"])
            self.assertFalse(body["background"])
            self.assertEqual(body["service_tier"], "default")
        with self.assertRaises(RuntimeError):
            budget.request(request)

    def test_denies_large_stateful_or_hosted_requests(self):
        budget = budget_module.Budget()
        for extra in (
            {"input": "x" * budget_module.MAX_REQUEST_BYTES},
            {"previous_response_id": "rs_test"},
            {"conversation": "test"},
            {"tools": [{"type": "web_search"}]},
            {"model": "different-model"},
        ):
            with self.assertRaises(ValueError):
                budget.request(json.dumps({"model": budget_module.MODEL, **extra}).encode())
        self.assertEqual(budget.remaining, budget_module.MAX_CALLS)


class PatchTests(unittest.TestCase):
    @contextlib.contextmanager
    def fixture(self):
        previous = os.getcwd()
        with tempfile.TemporaryDirectory() as path:
            os.chdir(path)
            try:
                subprocess.run(["git", "init", "-q"], check=True)
                for filename in ("game.js", "assets/bgm/01.mp3"):
                    file = Path(filename)
                    file.parent.mkdir(parents=True, exist_ok=True)
                    file.write_text("original\n")
                subprocess.run(["git", "add", "."], check=True)
                subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
                                "commit", "-qm", "test fixture"], check=True)
                yield
            finally:
                os.chdir(previous)

    def test_accepts_existing_game_text(self):
        with self.fixture():
            Path("game.js").write_text("changed\n")
            subprocess.run(["git", "add", "."], check=True)
            patch_module.check()

    def test_refuses_audio_and_deletions(self):
        for operation in ("audio", "delete"):
            with self.subTest(operation=operation), self.fixture():
                if operation == "audio":
                    Path("assets/bgm/01.mp3").write_text("changed\n")
                else:
                    Path("game.js").unlink()
                subprocess.run(["git", "add", "-A"], check=True)
                with self.assertRaises(SystemExit):
                    patch_module.check()


if __name__ == "__main__":
    unittest.main()
