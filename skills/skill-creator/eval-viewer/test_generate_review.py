#!/usr/bin/env python3
"""Tests for generate_review.py."""

import importlib.util
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).with_name("generate_review.py")
SPEC = importlib.util.spec_from_file_location("generate_review", MODULE_PATH)
assert SPEC is not None
generate_review = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(generate_review)


class GenerateReviewTests(unittest.TestCase):
    def test_inline_data_cannot_close_script_tag(self) -> None:
        payload = "</script><script>globalThis.pwned = true</script>"
        html = generate_review.generate_html(
            runs=[
                {
                    "id": "run-1",
                    "prompt": payload,
                    "outputs": [{"name": "output.txt", "type": "text", "content": payload}],
                    "grading": {
                        "summary": {"pass_rate": 1.0, "passed": 1, "failed": 0, "total": 1},
                        "expectations": [{"text": payload, "passed": True, "evidence": payload}],
                    },
                }
            ],
            skill_name=payload,
            previous={"run-1": {"feedback": payload, "outputs": []}},
            benchmark={"name": payload},
        )

        self.assertNotIn("</script><script>", html)
        self.assertIn("\\u003c/script\\u003e\\u003cscript\\u003e", html)


if __name__ == "__main__":
    unittest.main()
