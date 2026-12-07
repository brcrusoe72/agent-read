import unittest
from contextlib import redirect_stderr
from io import StringIO
from unittest.mock import patch

from agent_read.cli import main
from agent_read.killchain import read


class CharacterLimitTests(unittest.TestCase):
    def test_invalid_library_limit_never_visits_url(self):
        with patch("agent_read.killchain.is_safe_url") as check:
            for limit in (0, -1):
                result = read("https://example.org/", max_chars=limit)
                self.assertFalse(result.ok)
                self.assertIn("max_chars", result.error)
            check.assert_not_called()

    def test_invalid_cli_limit_never_dispatches_batch(self):
        with patch("agent_read.cli._read_all") as dispatch:
            for limit in ("0", "-1"):
                with redirect_stderr(StringIO()), self.assertRaises(SystemExit) as raised:
                    main(["--max-chars", limit, "https://example.org/"])
                self.assertEqual(raised.exception.code, 2)
            dispatch.assert_not_called()
