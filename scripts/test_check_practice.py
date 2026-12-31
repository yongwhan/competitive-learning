from contextlib import redirect_stderr
from io import StringIO
import sys
import unittest
from unittest.mock import patch

import check_practice


class LearnerOutputTest(unittest.TestCase):
    def test_invalid_text_reports_the_case(self):
        run = check_practice.subprocess.run

        def invalid_output(_command, **kwargs):
            return run([sys.executable, "-c", "import sys; sys.stdout.buffer.write(bytes([255]))"],
                       **kwargs)

        diagnostics = StringIO()
        with patch.object(check_practice.subprocess, "run", invalid_output), redirect_stderr(diagnostics):
            status = check_practice.check([{"input": "", "output": "0\n"}], "unused")

        self.assertEqual(status, 1)
        self.assertEqual(diagnostics.getvalue(), "Case 1: program output is not valid UTF-8 text.\n")
