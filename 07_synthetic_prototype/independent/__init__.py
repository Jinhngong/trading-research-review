"""Blind independent implementation of the synthetic-only specification files.

prototype, provisional configuration

Derived from specs/ and schemas/ alone.  Nothing this package produces is a
research result: all data is synthetic and no setting is approved.

    from impl import run
    out = run(data, run_spec)                 # an ordinary run
    out = run(data, run_spec, test_inputs)    # a test with inputs of IC-89

Section numbers in comments point at the rule modules (SPEC, VAL), "IC-nn" at
specs/rules/IC_IMPLEMENTATION_CONVENTIONS.md and "INTERFACE" at
schemas/INTERFACE.md.  "AMB-nn" points at impl/AMBIGUITIES.md.
"""

from .engine import run
from .frozen import SpecError
from .market import InputError

__all__ = ["run", "InputError", "SpecError"]
