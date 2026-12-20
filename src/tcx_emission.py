"""TCoinX issuance arithmetic reference model; not production consensus code."""

UNITS_PER_TCX = 100_000_000
MAX_MONEY = 15_000_000 * UNITS_PER_TCX
INITIAL_SUBSIDY = 50 * UNITS_PER_TCX
HALVING_INTERVAL = 150_000


def block_subsidy(height: int) -> int:
    """Return proposed block subsidy in base units for a non-negative height."""
    if not isinstance(height, int) or isinstance(height, bool) or height < 0:
        raise ValueError("height must be a non-negative integer")
    halvings = height // HALVING_INTERVAL
    if halvings >= INITIAL_SUBSIDY.bit_length():
        return 0
    return INITIAL_SUBSIDY >> halvings


def split_subsidy(height: int) -> tuple[int, int]:
    """Return (miner share, founder reserve); founder gets floor(10%)."""
    subsidy = block_subsidy(height)
    founder = subsidy // 10
    return subsidy - founder, founder


def scheduled_issuance_through_height(last_height: int) -> tuple[int, int, int]:
    """Return (total, miner total, founder total) through inclusive height."""
    if not isinstance(last_height, int) or isinstance(last_height, bool) or last_height < -1:
        raise ValueError("last_height must be an integer >= -1")
    total = miner_total = founder_total = 0
    for height in range(last_height + 1):
        miner, founder = split_subsidy(height)
        miner_total += miner
        founder_total += founder
        total += miner + founder
    if total > MAX_MONEY:
        raise AssertionError("scheduled issuance exceeds hard cap")
    return total, miner_total, founder_total
