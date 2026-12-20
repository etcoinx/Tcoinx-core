import unittest

from src.tcx_emission import (
    HALVING_INTERVAL, INITIAL_SUBSIDY, MAX_MONEY,
    block_subsidy, split_subsidy,
)


class EmissionTests(unittest.TestCase):
    def test_initial_reward_and_split(self):
        self.assertEqual(block_subsidy(0), 50 * 100_000_000)
        miner, founder = split_subsidy(0)
        self.assertEqual(miner, 45 * 100_000_000)
        self.assertEqual(founder, 5 * 100_000_000)
        self.assertEqual(miner + founder, block_subsidy(0))

    def test_halving_boundaries(self):
        self.assertEqual(block_subsidy(HALVING_INTERVAL - 1), INITIAL_SUBSIDY)
        self.assertEqual(block_subsidy(HALVING_INTERVAL), INITIAL_SUBSIDY // 2)
        self.assertEqual(block_subsidy(2 * HALVING_INTERVAL), INITIAL_SUBSIDY // 4)

    def test_split_sums_to_subsidy(self):
        for height in (0, 1, 149999, 150000, 300000, 900000, 3000000):
            miner, founder = split_subsidy(height)
            self.assertEqual(miner + founder, block_subsidy(height))

    def test_subsidy_eventually_zero(self):
        self.assertEqual(block_subsidy(150000 * 40), 0)

    def test_invalid_heights(self):
        for height in (-1, 1.5, True):
            with self.assertRaises(ValueError):
                block_subsidy(height)

    def test_geometric_schedule_within_cap(self):
        total = 0
        for era in range(64):
            subsidy = block_subsidy(era * HALVING_INTERVAL)
            if subsidy == 0:
                break
            total += subsidy * HALVING_INTERVAL
        self.assertLessEqual(total, MAX_MONEY)
        self.assertGreater(total, MAX_MONEY - 100_000_000)


if __name__ == "__main__":
    unittest.main()
