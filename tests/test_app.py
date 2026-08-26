import unittest
import math
from app import HeuristicEngine

class TestConvertCPToWinProbability(unittest.TestCase):
    def test_zero_cp(self):
        """0 centipawns should result in exactly 50% win probability."""
        result = HeuristicEngine.convert_cp_to_win_probability(0.0)
        self.assertAlmostEqual(result, 50.0)

    def test_positive_cp(self):
        """Positive centipawns should result in >50% win probability."""
        result = HeuristicEngine.convert_cp_to_win_probability(100.0)
        self.assertGreater(result, 50.0)
        self.assertLess(result, 100.0)

    def test_negative_cp(self):
        """Negative centipawns should result in <50% win probability."""
        result = HeuristicEngine.convert_cp_to_win_probability(-100.0)
        self.assertLess(result, 50.0)
        self.assertGreater(result, 0.0)

    def test_upper_bound(self):
        """Upper bound of 4000 centipawns should result in close to 100% win probability."""
        result = HeuristicEngine.convert_cp_to_win_probability(4000.0)
        self.assertAlmostEqual(result, 100.0, places=4)

    def test_lower_bound(self):
        """Lower bound of -4000 centipawns should result in close to 0% win probability."""
        result = HeuristicEngine.convert_cp_to_win_probability(-4000.0)
        self.assertAlmostEqual(result, 0.0, places=4)

    def test_clamp_upper(self):
        """Values greater than 4000 should be clamped to 4000."""
        result_4000 = HeuristicEngine.convert_cp_to_win_probability(4000.0)
        result_5000 = HeuristicEngine.convert_cp_to_win_probability(5000.0)
        self.assertEqual(result_4000, result_5000)

    def test_clamp_lower(self):
        """Values less than -4000 should be clamped to -4000."""
        result_minus_4000 = HeuristicEngine.convert_cp_to_win_probability(-4000.0)
        result_minus_5000 = HeuristicEngine.convert_cp_to_win_probability(-5000.0)
        self.assertEqual(result_minus_4000, result_minus_5000)

    def test_symmetry(self):
        """Win probability should be symmetric around 0 centipawns."""
        cp = 150.0
        prob_win = HeuristicEngine.convert_cp_to_win_probability(cp)
        prob_loss = HeuristicEngine.convert_cp_to_win_probability(-cp)
        self.assertAlmostEqual(prob_win - 50.0, 50.0 - prob_loss)

if __name__ == '__main__':
    unittest.main()
