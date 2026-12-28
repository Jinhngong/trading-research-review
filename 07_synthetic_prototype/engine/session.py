"""What a session accumulates while it is modelled, and how it is written out."""
from fractions import Fraction

from .common import num


class Session:
    def __init__(self, date, eq, cfg):
        self.date, self.eq, self.cfg = date, eq, cfg
        self.flags, self.context = set(), set()
        self.unpriced = False
        self.trades, self.decisions, self.orders = [], [], []
        self.recovered = self.warmup = self.own = False
        self.band_vwap = [0, 0]                         # IC-90
        self.fields = {}

    def flag(self, *names):
        self.flags.update(n for n in names if n)

    def fail(self, flag, *contexts):
        """No return can be recorded: modelling stops here (IC-37)."""
        self.unpriced = True
        self.flag(flag)
        self.context.update(contexts)

    def see(self, bar):
        """A rule of this session read this bar (IC-10)."""
        if bar is not None and bar.recovered:
            self.recovered = True
        return bar

    def finish(self):
        """Returns (record, status, net, ret), the last two exact."""
        for t in self.trades:
            self.flags.update(t["flags"])
        if self.recovered:
            self.flag("recovered_second_source")
        eq = self.eq
        opened = bool(self.trades)
        self.own = self.unpriced                        # unpriced for its own reason
        if self.warmup:
            status = "warmup"
        else:
            if not eq.known and (opened or self.unpriced):  # SPEC 0.3 rules 3, 4
                self.unpriced = True
                self.flag("equity_unknown")
            status = "unpriced" if self.unpriced else "priced"
        net = ret = None
        if status == "priced":
            net = sum((t["shares"] * t["rps"] for t in self.trades), 0)
            ret = 0 if not self.trades else net / eq.A
        for t in self.trades:
            self._close_trade(t, status, eq)
        rec = {"date": self.date, "status": status, "equity_status": eq.status,
               "A": num(eq.value()), "net": num(net), "ret": num(ret),
               "flags": [] if status == "warmup" else sorted(self.flags),
               "unpriced_context": sorted(self.context) if status == "unpriced" else []}
        rec.update({k: num(v) if not isinstance(v, (list, type(None))) else v
                    for k, v in self.fields.items()})
        return rec, status, net, ret

    def _close_trade(self, t, status, eq):
        rps = t.pop("rps")
        adv = t.pop("adv_rps", None)
        t["result_per_share"] = num(rps)
        net = t["shares"] * rps if status == "priced" else None
        t["net"] = num(net)
        if self.cfg.strategy == "A":
            r, cfg = t.pop("_R_real"), self.cfg
            t["R_real"] = num(r)
            if cfg.family == "exec" and t["shares"] is not None and eq.known:   # IC-90
                t["account_risk"] = num(t["shares"] * (
                    r + cfg.s_in + cfg.s_stop + 2 * cfg.c) / eq.A)
            t["R_budget"] = None if net is None else num(
                net / (eq.A * Fraction(cfg.fixed["risk_fraction"])))
            t["R_stop"] = num(rps / r) if rps is not None and r > 0 else None
            t["adv_net"] = num(t["shares"] * adv) if (
                adv is not None and status == "priced") else None
        t["flags"] = sorted(t["flags"])
        for k in ("entry_ref", "entry_price", "exit_ref", "exit_price", "stop",
                  "target", "adv_exit_ref", "adv_exit_price"):
            t[k] = num(t.get(k))


def new_trade(date, side, shares, minute_name, ref, price, fill_class):
    return {"date": date, "side": side, "shares": shares, "entry_bar": minute_name,
            "entry_ref": ref, "entry_price": price, "entry_class": fill_class,
            "stop": None, "target": None, "exit_bar": None, "exit_ref": None,
            "exit_price": None, "exit_class": None, "exit_type": None,
            "stop_exit_ref": None, "adv_exit_ref": None, "adv_exit_price": None,
            "R_real": None, "R_budget": None, "R_stop": None, "adv_net": None,
            "account_risk": None, "entry_participation": None, "exit_participation": None,
            "flags": set(), "rps": None}
