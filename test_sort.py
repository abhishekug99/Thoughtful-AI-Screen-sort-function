from sort import sort
import unittest

class TestSort(unittest.TestCase):
        # STANDARD cases
        def test_standard_small(self):
            self.assertEqual(sort(10, 10, 10, 1), "STANDARD")

        def test_standard_just_below_thresholds(self):
            # volume just under 1,000,000 and all dimensions < 150 and mass < 20
            self.assertEqual(sort(100, 100, 99, 19.999), "STANDARD")

        # SPECIAL cases (bulky only)
        def test_special_bulky_by_volume_eq_threshold(self):
            # 100 * 100 * 100 = 1,000,000
            self.assertEqual(sort(100, 100, 100, 5), "SPECIAL")

        def test_special_bulky_by_dimension_eq_threshold(self):
            self.assertEqual(sort(150, 10, 10, 1), "SPECIAL")

        # SPECIAL cases (heavy only)
        def test_special_heavy_eq_threshold(self):
            self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")

        # REJECTED cases (both)
        def test_rejected_both_by_volume_and_mass(self):
            self.assertEqual(sort(100, 100, 100, 20), "REJECTED")

        def test_rejected_both_by_dimension_and_mass(self):
            self.assertEqual(sort(150, 10, 10, 25), "REJECTED")

        # Validation
        def test_negative_input_raises(self):
            with self.assertRaises(ValueError):
                sort(-1, 10, 10, 1)

        def test_non_numeric_raises(self):
            with self.assertRaises(TypeError):
                sort("100", 10, 10, 1)  # type: ignore

if __name__ == "__main__":
    unittest.main()
