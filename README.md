# TCoinX Core

TCoinX (TCX) is an independent, Bitcoin-inspired proof-of-work blockchain project.

> **Development status:** protocol foundation / research prototype. This repository is not a production node, wallet, mining client, or audited consensus implementation.

## Current protocol proposal

- Maximum money supply: **15,000,000 TCX** (1 TCX = 100,000,000 base units).
- Initial block subsidy: **50 TCX**.
- Halving interval: **150,000 blocks**.
- Founder allocation target: **10% of the same 15,000,000 TCX cap** (1,500,000 TCX), not additional supply.
- Founder vesting proposal: linear release over four years from a yet-to-be-fixed activation timestamp.
- Transparent allocation: founder reserve and miner share are recorded separately and must be auditable.

The proposed allocation split is 90% to miners and 10% to the founder vesting reserve from each block subsidy. Thus the initial 50 TCX subsidy is split into 45 TCX miner reward and 5 TCX founder reserve. Both portions halve together. Consensus must enforce a single combined supply cap; no separate founder mint is permitted.

## Repository map

- `consensus/params.json`: proposed chain parameters.
- `docs/consensus-design.md`: design notes and unresolved activation decisions.
- `src/tcx_emission.py`: Python reference calculator, not production consensus code.
- `tests/test_emission.py`: arithmetic regression tests.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Next stages

1. Freeze genesis timestamp/hash, network magic, ports, chain ID and remaining consensus parameters.
2. Implement consensus changes in a pinned Bitcoin Core-derived C++ codebase.
3. Add deterministic consensus, regtest and cross-platform build tests.
4. Obtain independent security review before public testnet.
5. Do not use this prototype for real funds.

Never commit private keys, seed phrases, wallet files, credentials, or production secrets. See [SECURITY.md](SECURITY.md).
