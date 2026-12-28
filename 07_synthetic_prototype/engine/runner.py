"""One run: configuration, sessions in order, output (schemas/INTERFACE.md)."""
import copy
from fractions import Fraction

from . import cell as cells
from . import codefiles, notebooks, strategy_a, strategy_b
from .common import LABEL, num, t2m
from .config import Refused, configure, own_settings
from .equity import Equity
from .ledger import Ledger
from .table import Table


def run(data, run_spec, ledger=False, test_inputs=None):
    run_spec, test_inputs = copy.deepcopy((run_spec, None if test_inputs == {} else test_inputs))
    try:
        cfg = configure(run_spec, test_inputs)
    except Refused as r:
        return {"label": LABEL, "settings": own_settings(run_spec.get("spec_id")),
                "status": "refused",
                "refusal": str(r), "test_inputs": test_inputs}
    led = Ledger(ledger, cfg.feed)
    check_dates(cfg, data)
    tab = Table(data, cfg.strategy, led)
    out = {"label": LABEL, "status": "completed", "spec_id": cfg.spec_id,
           "spec_hash": cfg.spec_hash, "settings": cfg.settings_out, "run": run_spec,
           "test_inputs": test_inputs,
           "sessions": [], "trades": [], "decisions": [], "orders": [], "cell": None}
    if cfg.family == "nb":
        out["sessions"], out["trades"] = notebooks.run_file(cfg, tab)
    elif cfg.family == "code":
        s, t, d, cls = codefiles.run_file(cfg, tab)
        out.update(sessions=s, trades=t, decisions=d,
                   cell={"withheld": "F-B12", "class": cls})
    else:
        simulate(cfg, tab, led, out)
    if ledger:
        out["ledger"], out["log"] = led.rows, tab.log + tab.missing()
    return out


def simulate(cfg, tab, led, out):
    eq, ledger_on = Equity(cfg), led.on
    step = strategy_a if cfg.strategy == "A" else strategy_b
    done = []
    for d in tab.cal:
        if not cfg.first <= d <= cfg.last:
            continue
        s = step.run_session(cfg, tab, led, eq, d)
        s.equity_was_known = eq.known
        rec, status, net, ret = s.finish()
        led.session(session=d, A=rec["A"], equity_status=rec["equity_status"],
                    status=status, net=rec["net"], equity_rule=cfg.settings["equity_rule"])
        done.append((d, s, status, ret, rec["flags"]))
        if cfg.family == "exec":
            for t in s.trades:
                participation(tab, d, t)
        if ledger_on:
            for t in s.trades:
                fills(cfg, led, d, t)
        out["sessions"].append(rec)
        out["trades"] += s.trades
        out["decisions"] += s.decisions
        out["orders"] += s.orders
        eq.close_session(status, net)
    out["cell"] = cells.cell(done, eq.fre)
    if cfg.fixed.get("position_rule") == "B1-paper":    # IC-90
        out["cell"]["band_vwap"] = {k: sum(x[1].band_vwap[i] for x in done) for i, k in
                                    enumerate(("above_band_below_vwap",
                                               "below_band_above_vwap"))}


def participation(tab, d, t):
    """IC-90: shares over the volume of the bar each price comes from."""
    for leg in ("entry", "exit"):
        if t["shares"] is not None and t[leg + "_bar"] is not None:
            t[leg + "_participation"] = num(
                Fraction(t["shares"], tab.bar(d, t2m(t[leg + "_bar"])).v))


def check_dates(cfg, data):
    """IC-87: a fault of the input, not a refusal. Notebook and code files have no
    use for `first`."""
    cal = {d for d, _ in data["calendar"]}
    first = cfg.history_start if cfg.family in ("nb", "code") else cfg.first
    if not cfg.history_start <= first <= cfg.last or not {
            cfg.history_start, first, cfg.last} <= cal:
        raise ValueError("history_start, first and last must be calendar sessions, in order")


def fills(cfg, led, d, t):
    """Both legs of a trade, with the source of each price (ARCH 6)."""
    same = t["entry_class"] == "idealised:same_print_as_decision"
    common = dict(session=d, side=t["side"], entry_level=cfg.level)
    led.fill(leg="entry", bar=t["entry_bar"], price=t["entry_ref"],
             fill_class=t["entry_class"], stop_exit_ref=None, flags=[],
             fill_price_source="bar_close" if same else "bar_open", **common)
    if t["exit_type"] is None:
        return
    source = {"stop": "bar_open" if t["stop_exit_ref"] == "gap_open" else "stop_level",
              "target": "limit_level" if t["exit_ref"] == t["target"] else "bar_open",
              "scheduled": "bar_close", "through_stop": "bar_open",
              "signal": "bar_close" if t["exit_class"] ==
                        "idealised:same_print_as_decision" else "bar_open"}
    led.fill(leg="exit", bar=t["exit_bar"], price=t["exit_ref"],
             fill_class=t["exit_class"], stop_exit_ref=t["stop_exit_ref"],
             fill_price_source=source[t["exit_type"]], flags=t["flags"], **common)
