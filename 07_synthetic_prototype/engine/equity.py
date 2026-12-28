"""Account equity across sessions (SPEC 0.3)."""
from fractions import Fraction


class Equity:
    def __init__(self, cfg):
        self.fre = cfg.get("equity_rule") == "fre"
        self.A_0 = Fraction(cfg.A_0)
        self.A = self.A_0
        self.known = True

    @property
    def status(self):
        return "known" if self.known else "unknown"

    def value(self):
        return self.A if self.known else None

    def close_session(self, status, net):
        """`status` is the session's: priced, unpriced or warmup."""
        if self.fre or status == "warmup":
            return
        if not self.known:
            return                          # unknown stays unknown to the end
        if status == "unpriced":
            self.known, self.A = False, None
        else:
            self.A += net
