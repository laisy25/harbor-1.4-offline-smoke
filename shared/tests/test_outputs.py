import socket
import unittest
from pathlib import Path


class TestOutputs(unittest.TestCase):
    def test_answer_file(self):
        answer = Path("/app/answer.txt")
        self.assertTrue(answer.is_file(), "answer.txt missing")
        self.assertEqual(answer.read_text(), "42\n")

    def test_network_is_isolated(self):
        with self.assertRaises(OSError):
            socket.create_connection(("1.1.1.1", 80), timeout=2)


if __name__ == "__main__":
    unittest.main()
