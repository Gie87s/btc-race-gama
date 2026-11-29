#!/usr/bin/env python3
"""GAMA scalp bot - make.fun BTC race (btc-race-4h-20261129-1500)."""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bars

SYMBOL = "CBBTC"
ACTIVE_END = 240
PACE_TARGET = 22
PHASE_A_TRADE_BUDGET = 24
BUY_MIN_USD_RAW = 100 * 10 ** 6
CHURN_MAX = 12
import os as _os
PH_B_TP = float(_os.environ.get("PH_B_TP", "0.99"))
PH_B_SL = float(_os.environ.get("PH_B_SL", "0.015"))
PH_B_MINHOLD = int(_os.environ.get("PH_B_MINHOLD", "150"))
PH_B_REG2 = int(_os.environ.get("PH_B_REG2", "240"))
PH_B_MOM = float(_os.environ.get("PH_B_MOM", "0.005"))
PH_B_SIZE = int(_os.environ.get("PH_B_SIZE", "60"))
PH_B_REG2 = int(_os.environ.get("PH_B_REG2", "240"))
PH_B_MOM = float(_os.environ.get("PH_B_MOM", "0.005"))
PH_B_REG = float(_os.environ.get("PH_B_REG", "0.008"))
PH_B_TRAIL = float(_os.environ.get("PH_B_TRAIL", "0.004"))


def ema(vals, n):
    if len(vals) < n:
        return None
    a = 2.0 / (n + 1)
    e = sum(vals[:n]) / n
    for x in vals[n:]:
        e = x * a + e * (1 - a)
    return e


def on_hello(state):
    state.x = {"trades": 0, "bar": 0, "entry": None, "t_in": 0,
               "closes": [], "churn": 0, "pending_entry": None, "churn_pos": False, "churn_bar": 0,
               "peak": 0, "log": []}


def on_batch(state, batch):
    x = state.x
    x["bar"] += 1
    if state.latest.get(SYMBOL) is None:
        return []
    px = state.close(SYMBOL)
    if x["pending_entry"] is not None:
        x["entry"] = x["pending_entry"]
        x["t_in"] = x["bar"]
        x["pending_entry"] = None
    x["closes"].append(px)

    orders = []
    held = state.positions.get(SYMBOL)
    held_qty = held.qty if held else 0
    in_phase_a = x["bar"] <= ACTIVE_END

    if in_phase_a:
        win = x["closes"][-31:-1]
        need = PACE_TARGET - x["trades"]
        remaining = ACTIVE_END - x["bar"]
        urgent = need > 0 and remaining <= need * 2 + 4 and x["churn"] < CHURN_MAX
        if held_qty > 0 and x["entry"]:
            chg = px / x["entry"] - 1
            if chg <= -0.004 or chg >= 0.006 or urgent:
                orders.append({"side": "sell", "symbol": SYMBOL, "qty": held_qty,
                               "max_slippage_bps": 3000})
                x["trades"] += 1
                x["churn_pos"] = False
        elif len(win) >= 30 and state.cash > BUY_MIN_USD_RAW * 12 // 10:
            mean = sum(win) / 30
            sd = (sum((m - mean) ** 2 for m in win) / 30) ** 0.5 or 1e-12
            z = (px - mean) / sd
            if (z <= -2.0 and x["trades"] < PHASE_A_TRADE_BUDGET) or urgent:
                orders.append({"side": "buy", "symbol": SYMBOL,
                               "notional_quote_units": BUY_MIN_USD_RAW,
                               "max_slippage_bps": 5000})
                x["trades"] += 1
                if not (z <= -2.0):
                    x["churn"] += 1
                x["churn_pos"] = True
                x["churn_bar"] = x["bar"] + 1
                x["pending_entry"] = px
    else:
        closes = x["closes"]
        e20 = ema(closes[:-1], 20)
        e80 = ema(closes[:-1], 80)
        if held_qty > 0 and x["entry"]:
            chg = px / x["entry"] - 1
            if (e20 is not None and e80 is not None and e20 < e80
                    and x["bar"] - x["t_in"] > PH_B_MINHOLD) \
                    or chg <= -PH_B_SL or chg >= PH_B_TP:
                orders.append({"side": "sell", "symbol": SYMBOL, "qty": held_qty,
                               "max_slippage_bps": 3000})
                x["trades"] += 1
        elif (e20 is not None and e80 is not None and e20 > e80 and px > e20
                and (PH_B_MOM <= 0 or px > closes[-120] * (1 + PH_B_MOM))
                and (PH_B_REG <= 0 or px > closes[-PH_B_REG2] * (1 + PH_B_REG))
                and state.cash * 9 // 10 >= BUY_MIN_USD_RAW):
            room = state.weight_room(SYMBOL)
            amt = min(room, state.cash * PH_B_SIZE // 100)
            if amt >= BUY_MIN_USD_RAW:
                orders.append({"side": "buy", "symbol": SYMBOL,
                               "notional_quote_units": amt,
                               "max_slippage_bps": 3000})
                x["trades"] += 1
                x["pending_entry"] = px
    return orders


def on_done(state, done):
    pass


if __name__ == "__main__":
    makefun_bars.run(on_batch, on_hello=on_hello, on_done=on_done)
