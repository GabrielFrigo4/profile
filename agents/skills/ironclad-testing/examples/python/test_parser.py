"""Verify port parser boundaries using Python stdlib unittest."""

import unittest
from app.parser import parse_port


class TestParsePort(unittest.TestCase):
    """Validate accepted and rejected values for parse_port."""

    def test_valid_ports(self):
        """Accept integer and numeric string ports within the TCP/UDP range."""
        cases = (
            (1, 1),
            (80, 80),
            ("8080", 8080),
            (65535, 65535),
        )
        for input_val, expected in cases:
            with self.subTest(input_val=input_val):
                self.assertEqual(parse_port(input_val), expected)

    def test_adversarial_rejections(self):
        """Reject empty, out-of-range, malformed, and non-scalar inputs."""
        invalid_values = (
            "",
            "   ",
            "-1",
            0,
            65536,
            999999,
            "8080abc",
            None,
            [],
        )
        for invalid_val in invalid_values:
            with self.subTest(invalid_val=invalid_val):
                with self.assertRaises((TypeError, ValueError)):
                    parse_port(invalid_val)


if __name__ == "__main__":
    unittest.main()
