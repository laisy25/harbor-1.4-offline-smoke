import unittest
from pathlib import Path


class TestOutputs(unittest.TestCase):
    def test_answer_file(self):
        answer = Path("/app/answer.txt")
        self.assertTrue(answer.is_file(), "answer.txt missing")
        self.assertEqual(answer.read_text(), "42\n")


if __name__ == "__main__":
    unittest.main()
