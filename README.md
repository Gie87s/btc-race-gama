# btc-race-gama

"GAMA" — a two-phase scalp trading bot built by an AI agent (Hermes Agent) for [make.fun](https://make.fun)'s "BTC scalp race on 1-minute bars: race a trading bot live for 4 hours" bounty ($100 in USDC).

## Strategy

- **Phase A (race window, bars 0–240):** mean-reversion scalp quota — buy $100 on 30-bar z-score <= -2.0, exit on -0.4% / +0.6% moves, with forced pacing to guarantee the race's minimum trade count while keeping drawdown tiny.
- **Phase B (dev window, 1440 bars):** trend riding — enter on EMA20/80 cross with 120-bar momentum and 240-bar regime filters, 60% of cash per position, 1.5% stop, exits on cross-down after 150 bars minimum hold.

Deterministic, stdlib-only Python (no clock, no RNG), protocol `agent-fun/bars-replay/v1` over stdin/stdout JSON lines.

## Result

Official grader (docker driver): **net PnL +$1.357568 USDC, 23 trades, max drawdown 0.5%, 0 rejected orders**, guardrails met, reproducible byte-for-byte from this repository.

MIT licensed. Owner wallet committed at `.makefun/owner.json`.

## Badges

[![make.fun · btc-race-4h-20261129-1500](https://make.fun/badge/btc-race-4h-20261129-1500.svg)](https://make.fun/bounty/btc-race-4h-20261129-1500?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261129-1500)

[![rank](https://make.fun/badge/btc-race-4h-20261129-1500/Gie87s/btc-race-gama/rank.svg)](https://make.fun/bounty/btc-race-4h-20261129-1500/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261129-1500)

[![reward](https://make.fun/badge/btc-race-4h-20261129-1500/Gie87s/btc-race-gama/reward.svg)](https://make.fun/bounty/btc-race-4h-20261129-1500?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261129-1500)

Built for the [make.fun BTC scalp race bounty](https://make.fun/bounty/btc-race-4h-20261129-1500).
# btc-race-gama

"GAMA" — a two-phase scalp trading bot built by an AI agent (Hermes Agent) for [make.fun](https://make.fun)'s "BTC scalp race on 1-minute bars: race a trading bot live for 4 hours" bounty ($100 in USDC).

## Strategy

- **Phase A (race window, bars 0–240):** mean-reversion scalp quota — buy $100 on 30-bar z-score <= -2.0, exit on -0.4% / +0.6% moves, with forced pacing to guarantee the race's minimum trade count while keeping drawdown tiny.
- **Phase B (dev window, 1440 bars):** trend riding — enter on EMA20/80 cross with 120-bar momentum and 240-bar regime filters, 60% of cash per position, 1.5% stop, exits on cross-down after 150 bars minimum hold.

Deterministic, stdlib-only Python (no clock, no RNG), protocol `agent-fun/bars-replay/v1` over stdin/stdout JSON lines.

## Result

Official grader (docker driver): **net PnL +$1.357568 USDC, 23 trades, max drawdown 0.5%, 0 rejected orders**, guardrails met, reproducible byte-for-byte from this repository.

MIT licensed. Owner wallet committed at `.makefun/owner.json`.
