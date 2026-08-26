import unittest
from app import EloCurriculumManager

class TestEloCurriculumManager(unittest.TestCase):
    def test_get_tier_label(self):
        # TIER 0
        self.assertEqual(EloCurriculumManager.get_tier_label(0), "TIER 0: GENESIS (Foundational Vectors)")
        self.assertEqual(EloCurriculumManager.get_tier_label(399), "TIER 0: GENESIS (Foundational Vectors)")
        self.assertEqual(EloCurriculumManager.get_tier_label(-100), "TIER 0: GENESIS (Foundational Vectors)")

        # TIER 1
        self.assertEqual(EloCurriculumManager.get_tier_label(400), "TIER 1: TACTICS & ECONOMY (Shield Active)")
        self.assertEqual(EloCurriculumManager.get_tier_label(999), "TIER 1: TACTICS & ECONOMY (Shield Active)")

        # TIER 2
        self.assertEqual(EloCurriculumManager.get_tier_label(1000), "TIER 2: POSITIONAL FOUNDATIONS")
        self.assertEqual(EloCurriculumManager.get_tier_label(1499), "TIER 2: POSITIONAL FOUNDATIONS")

        # TIER 3
        self.assertEqual(EloCurriculumManager.get_tier_label(1500), "TIER 3: STRATEGIC MASTERY")
        self.assertEqual(EloCurriculumManager.get_tier_label(1999), "TIER 3: STRATEGIC MASTERY")

        # TIER 4
        self.assertEqual(EloCurriculumManager.get_tier_label(2000), "TIER 4: GRANDMASTER INTUITION")
        self.assertEqual(EloCurriculumManager.get_tier_label(2500), "TIER 4: GRANDMASTER INTUITION")
        self.assertEqual(EloCurriculumManager.get_tier_label(3000), "TIER 4: GRANDMASTER INTUITION")

if __name__ == '__main__':
    unittest.main()
