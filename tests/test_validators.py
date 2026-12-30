import unittest
from utils.validators import validate_ports, validate_timeout


class ValidationTests(unittest.TestCase):
    def test_valid_port_range(self):
        self.assertEqual(validate_ports(1, 100), (1, 100))

    def test_reversed_range_fails(self):
        with self.assertRaises(ValueError):
            validate_ports(100, 1)

    def test_timeout_bounds(self):
        self.assertEqual(validate_timeout(0.5), 0.5)
        with self.assertRaises(ValueError):
            validate_timeout(10)


if __name__ == "__main__":
    unittest.main()
