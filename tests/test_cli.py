import json
import unittest
from io import StringIO
from unittest.mock import patch

from laughing_carnival.cli import format_text, main


class CliTests(unittest.TestCase):
    def test_format_text_contains_numbering(self) -> None:
        rendered = format_text(
            [{"name": "Captain Spark", "role": "juggler", "tagline": "Very loud."}]
        )
        self.assertIn("1. Captain Spark - juggler", rendered)

    def test_main_outputs_json(self) -> None:
        stdout = StringIO()
        with patch("sys.stdout", stdout):
            exit_code = main(["--lineup", "2", "--format", "json", "--seed", "4"])

        parsed = json.loads(stdout.getvalue())
        self.assertEqual(exit_code, 0)
        self.assertEqual(len(parsed), 2)


if __name__ == "__main__":
    unittest.main()

