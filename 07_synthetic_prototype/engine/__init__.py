"""Primary engine of the synthetic prototype.

Prototype, provisional configuration. Synthetic bars only: no output of this
package is a research result.

    from engine import run
    out = run(data, run_spec)                     # schemas/INTERFACE.md
    out = run(data, run_spec, ledger=True)        # adds out["ledger"]
"""
from .runner import run

__all__ = ["run"]
