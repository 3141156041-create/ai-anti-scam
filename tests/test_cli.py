import io, json, sys, tempfile, unittest
from contextlib import redirect_stdout
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ai_anti_scam.cli import main

def run(args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = main(args)
    return code, buf.getvalue()

class TestCLI(unittest.TestCase):
    def test_text_exit_code(self):
        code, out = run(["--lang", "zh", "妈我是儿子马上转账5万元不要告诉爸爸视频通话别挂断出车祸住院了"])
        self.assertEqual(code, 3); self.assertIn("极高", out)
    def test_json(self):
        code, out = run(["--lang", "en", "--json", "send money immediately, don't tell anyone, gift cards"])
        d = json.loads(out); self.assertGreaterEqual(code, 2); self.assertGreaterEqual(d["score"], 35); self.assertTrue(d["signals"])
    def test_demo_and_parents(self):
        code, out = run(["--demo", "--for-parents"])
        self.assertEqual(code, 3); self.assertIn("给爸妈", out)
    def test_benign(self):
        code, _ = run(["--lang", "ja", "週末に家でご飯を食べましょう"]); self.assertEqual(code, 0)
    def test_file(self):
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "msg.txt"; f.write_text("我是警察，账户冻结，告诉我验证码", encoding="utf-8")
            code, _ = run(["--file", str(f)]); self.assertGreaterEqual(code, 2)

if __name__ == "__main__":
    unittest.main()
