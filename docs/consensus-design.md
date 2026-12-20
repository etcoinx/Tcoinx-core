# TCoinX consensus and issuance design (proposal)

## Monetary units and cap

Use integer base units only: 1 TCX = 100,000,000 units. The hard combined cap is 15,000,000 TCX = 1,500,000,000,000,000 base units. Never use floating point in consensus code.

## Subsidy schedule

For height h >= 0, epoch = floor(h / 150,000), and subsidy(h) = 5,000,000,000 >> epoch base units. The subsidy reaches zero when integer shifting exhausts it. Transaction fees transfer existing value and are not new issuance.

The geometric schedule sums to 15,000,000 TCX before base-unit rounding: 50 × 150,000 × (1 + 1/2 + 1/4 + …). Integer truncation may leave a tiny amount unissued. The hard cap remains authoritative; never mint a rounding remainder outside the subsidy schedule.

## Founder allocation proposal

The founder allocation is part of, not in addition to, the 15,000,000 TCX cap:
- Founder target: 1,500,000 TCX (10%).
- Miner target: 13,500,000 TCX (90%).
- Split each subsidy into floor(10%) founder reserve and the remainder to miners. Initial 50 TCX means 5 TCX reserve and 45 TCX miner reward.
- Track the reserve separately and publicly. No independent founder mint or extra premine.
- Proposed vesting is linear over four years. Genesis/activation timestamp and exact unlock rules must be fixed before consensus implementation. Unvested reserve must not be spendable.

The per-block floor split is a transparent allocation policy, but does not mathematically guarantee an exact 1,500,000 TCX aggregate founder payout after rounding. Before launch, decide whether a deterministic rounding accumulator is needed and test aggregate issuance. Never exceed the combined cap.

## Consensus invariants

1. Total issued supply never exceeds 1,500,000,000,000,000 base units.
2. Coinbase claim <= subsidy + valid transaction fees.
3. Miner and founder outputs together <= block subsidy.
4. Founder reserve cannot be spent before vesting unlock.
5. All money arithmetic uses checked integers.
6. Every node computes identical results.

## Decisions still required

Genesis timestamp/hash, network magic, ports, chain ID, target block interval, difficulty algorithm and edge cases, proof-of-work limit, founder reserve script/accounting, exact four-year and unlock semantics, reorg handling, address format, fees, dust rules, activation heights, upgrade process, and pinned Bitcoin Core upstream version/commit.

This is a proposal, not activated consensus. Do not launch or represent it as production-ready until implemented, tested, and independently reviewed.
