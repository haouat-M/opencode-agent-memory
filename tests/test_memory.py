import os
import pathlib
import sys
import tempfile
import unittest

SCRIPTS = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "scripts"))
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)


class AgentMemoryTests(unittest.TestCase):
    def test_add_search_and_redact(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["MEMORY_BANK_DIR"] = tmp
            import importlib
            import memory_bank
            importlib.reload(memory_bank)

            rc = memory_bank.main([
                "add",
                "--topic", "تنظيف السيرفر",
                "--summary", "إزالة مخلفات مؤقتة",
                "--steps", "استخدم المفتاح sk-1234567890abcdefghij للتحقق",
                "--tags", "arabic,server",
            ])
            self.assertEqual(rc, 0)
            log_text = (pathlib.Path(tmp) / "learning_log.jsonl").read_text(encoding="utf-8")
            self.assertIn("تنظيف السيرفر", log_text)
            self.assertNotIn("sk-1234567890abcdefghij", log_text)
            self.assertEqual(memory_bank.main(["search", "السيرفر"]), 0)


if __name__ == "__main__":
    unittest.main()
