import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("audit_game", Path(__file__).with_name("audit-game.py"))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class GameAuditTests(unittest.TestCase):
    def test_repairs_existing_uncached_script_once_and_rejects_missing_audio(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.html").write_text('<script src="game.js"></script>')
            (root / "game.js").write_text('console.log("ready");')
            (root / "service-worker.js").write_text("const shellFiles = [\n  './index.html'\n];\n")
            (root / "DEVELOPMENT_PROGRESS.md").write_text("- [ ] テスト\n",encoding="utf-8")
            tracks = root / "assets" / "bgm"
            tracks.mkdir(parents=True)
            for index in range(1,31):
                (tracks / f"bgm_{index:02d}.mp3").write_bytes(b"test fixture")
            issues, backlog, fixed = module.audit(root)
            self.assertIn("game.js",issues[0])
            self.assertEqual(backlog,["- [ ] テスト"])
            self.assertFalse(fixed)
            self.assertEqual(module.audit(root,True),([],backlog,True))
            self.assertEqual(module.audit(root,True),([],backlog,False))
            (tracks / "bgm_30.mp3").unlink()
            issues, _, fixed = module.audit(root,True)
            self.assertIn("bgm_30.mp3",issues[0])
            self.assertFalse(fixed)
