"""Version 0.6.2 of the text, IC-94 only: the name of a label, and what the block
`manifest_fields` may be."""

import unittest

from independent import SpecError, run
from independent.config import SPEC_IDS, load_spec
from independent.tests.synth import spec
from independent.tests.test_input_and_files import EXEC, FD, FLAT, file_with

GRID = "Grid, at the levels of VAL §5"


def same(label):
    """Other spellings with the name of `label`."""
    name = label.split(",")[0]
    return {" " + name, name + " ", "  " + name + "  ", "\t" + name, name + "\n",
            name.upper(), name.lower(), name.swapcase(), " " + name.swapcase() + " ",
            name + ",", name + ", a tail", name + ", one tail, and another",
            name + " , white space before the comma", "\t" + name.upper() + "  ,x"}


def near(label):
    """Spellings close to `label` with a name of their own."""
    name = label.split(",")[0]
    names = {name + "x", "x" + name, name[:-1], name[:1] + " " + name[1:],
             name[:-1] + " " + name[-1:], name + " x, a tail", name + "; a tail",
             name + ".", "'" + name + "'", "a tail, " + name, ", " + name, "", " "}
    if " " in name:
        names |= {name.replace(" ", ""), name.replace(" ", "  "), name.replace(" ", "\t")}
    return sorted(names)


def fields_with_labels(spec_id):
    """(block, name, labels in use, defined alternatives) of a file."""
    config = load_spec(spec_id)
    for name, entry in config["settings"].items():
        yield "settings", name, [entry["value"]], entry["defined_alternatives"]
    if config["manifest_fields"]:
        margin = config["manifest_fields"]["margin_scenarios"]
        yield ("manifest_fields", "margin_scenarios", margin["values"],
               margin["defined_alternatives"])
        cost = config["manifest_fields"]["cost_model"]
        yield ("manifest_fields", "cost_model", [cost["value"]] + cost["scenarios"],
               cost["defined_alternatives"])


class Files(unittest.TestCase):
    def stops(self, spec_id, change, block=None, **changes):
        with file_with(spec_id, change, block):
            with self.assertRaises(SpecError):
                run(FLAT, spec(spec_id, FD, **changes))

    def runs(self, spec_id, change, block=None, **changes):
        with file_with(spec_id, change, block):
            return run(FLAT, spec(spec_id, FD, **changes))


class TheNameOfALabel(Files):
    """IC-94, "One label, one state"."""

    def test_the_same_name_in_two_places(self):
        for spec_id in SPEC_IDS:
            for block, name, in_use, alternatives in fields_with_labels(spec_id):
                for label in in_use + alternatives:
                    for spelling in same(label):
                        self.stops(spec_id, lambda b: b[name]["not_built"].append(spelling), block)

    def test_a_near_name_is_another_name(self):
        for spec_id in SPEC_IDS:
            plain = run(FLAT, spec(spec_id, FD))
            for block, name, in_use, alternatives in fields_with_labels(spec_id):
                for label in in_use + alternatives:
                    self.assertEqual(self.runs(
                        spec_id, lambda b: b[name]["not_built"].extend(near(label)), block),
                        plain, (spec_id, name, label))

    def test_the_grid(self):
        """The three spellings of the text, and the grid in use."""
        for spec_id in EXEC:
            for spelling in (GRID, " grid ", "GRID , at other levels", "\tGrid\n", "gRID,"):
                self.stops(spec_id, lambda f: f["cost_model"]["not_built"].append(spelling),
                           "manifest_fields")
                self.stops(spec_id, lambda f: f["cost_model"].update(
                    scenarios=[GRID], defined_alternatives=[], not_built=[spelling]),
                           "manifest_fields")
            for spelling in ("G rid", "Gri d", "Grids", "The Grid",
                             "Grid at the levels of VAL §5"):
                self.assertEqual(self.runs(
                    spec_id, lambda f: f["cost_model"]["not_built"].append(spelling),
                    "manifest_fields")["status"], "completed")

    def test_f_re_is_not_fre(self):
        def alternatives(not_built):
            return lambda s: s["equity_rule"].update(
                value="compound", defined_alternatives=["fre"], not_built=not_built)
        for spelling in ("FRE", " fre", "fre ", "fre , the fixed reference", " Fre\t,"):
            self.stops("A1-exec", alternatives([spelling]), "settings")
        out = self.runs("A1-exec", alternatives(["f re", "fr e", "free", "fr"]), "settings")
        self.assertEqual(out["status"], "completed")

    def test_white_space_and_case_are_those_of_unicode(self):
        def not_built(label):
            return lambda f: f["cost_model"]["not_built"].append(label)
        for spec_id in EXEC:
            plain = run(FLAT, spec(spec_id, FD))
            for spelling in ("\u00a0Gross", "Gross\u00a0", "Grid\u00a0, a tail", "\u2003S1\u3000",
                             "Groß", "GROß", "Gro\u1e9e", "\u017f1"):  # capital sharp s, long s
                self.stops(spec_id, not_built(spelling), "manifest_fields")
            # Inside a name a no-break space counts; a zero-width space is no white space.
            for spelling in ("Gro\u00a0ss", "\u200bGross", "Gross\u200b", "Gros", "Grös"):
                self.assertEqual(self.runs(spec_id, not_built(spelling), "manifest_fields"), plain)
            # Names serve this test only: as a scenario, `Groß` is not `Gross`.
            self.stops(spec_id, lambda f: f["cost_model"].update(scenarios=["Groß"]),
                       "manifest_fields")
            out = run(FLAT, spec(spec_id, FD, cost={"scenario": "Groß"}))
            self.assertEqual(out["refusal"], "cost_not_defined")

    def test_one_name_twice_in_one_list(self):
        for spec_id in SPEC_IDS:
            plain = run(FLAT, spec(spec_id, FD))
            for block, name, _, _ in fields_with_labels(spec_id):
                self.assertEqual(self.runs(spec_id, lambda b: b[name].update(
                    not_built=["other", " OTHER ", "other, a tail", "other"]), block), plain)

    def test_everywhere_else_a_label_counts_as_it_is_written(self):
        for spelling in ("FRE", " fre", "fre ", "fre, a tail"):
            for change in (dict(value=spelling, defined_alternatives=[]),
                           dict(value="compound", defined_alternatives=[spelling])):
                self.stops("A1-exec", lambda s: s["equity_rule"].update(change), "settings")
            out = run(FLAT, spec("A1-exec", FD, overrides={"equity_rule": spelling}))
            self.assertEqual(out["refusal"], "setting_not_defined")
        margin = load_spec("A1-exec")["manifest_fields"]["margin_scenarios"]["cap_table"]
        for spelling in ("m-1x", " M-1x", "M-1x ", "M-1x, a tail"):
            # The cap table follows, so the spelling alone is at fault.
            self.stops("A1-exec", lambda f: f["margin_scenarios"].update(
                values=[spelling], defined_alternatives=[],
                cap_table={spelling: margin["M-1x"]}), "manifest_fields")
            out = run(FLAT, spec("A1-exec", FD, margin={"scenario": spelling}))
            self.assertEqual(out["refusal"], "margin_not_defined")
        for spelling in ("s1", " S1", "S1 ", "S1, a tail"):
            self.stops("A1-exec", lambda f: f["cost_model"].update(scenarios=[spelling]),
                       "manifest_fields")
            out = run(FLAT, spec("A1-exec", FD, cost={"scenario": spelling}))
            self.assertEqual(out["refusal"], "cost_not_defined")
        for spelling in ("Grid", " " + GRID, GRID + " ", GRID.upper()):
            self.stops("A1-exec", lambda f: f["cost_model"].update(
                defined_alternatives=[spelling]), "manifest_fields")


class TheBlockManifestFields(Files):
    """IC-94, the item of that name."""

    NOT_NULL = ({}, [], "", 0, False, "null", [None], {"cost_model": {}})

    def test_an_exec_file_holds_its_two_fields(self):
        for spec_id in EXEC:
            fields = load_spec(spec_id)["manifest_fields"]
            self.assertEqual(set(fields), {"margin_scenarios", "cost_model"})
            for wrong in self.NOT_NULL + (None, list(fields), [fields],
                                          *({name: fields[name]} for name in fields),
                                          *(dict(fields, **{name: empty}) for name in fields
                                            for empty in (None, {}, [], ""))):
                self.stops(spec_id, lambda c: c.update(manifest_fields=wrong))

    def test_every_other_file_holds_null(self):
        fields = load_spec("B1-exec.text")["manifest_fields"]
        others = [spec_id for spec_id in SPEC_IDS if spec_id not in EXEC]
        self.assertEqual(len(others), 13)
        for spec_id in others:
            plain = run(FLAT, spec(spec_id, FD))
            self.assertEqual(plain["status"], "completed")
            self.assertEqual(self.runs(spec_id, lambda c: c.update(manifest_fields=None)), plain)
            for wrong in self.NOT_NULL + (fields,):
                self.stops(spec_id, lambda c: c.update(manifest_fields=wrong))

    def test_the_id_of_the_run_decides_and_not_the_key_in_the_file(self):
        fields = load_spec("A1-exec")["manifest_fields"]
        for spec_id in SPEC_IDS:
            is_exec = spec_id in EXEC
            plain = run(FLAT, spec(spec_id, FD))
            # The ID of a file of the other kind, of no file, and none at all.
            for key in ("A1-paper.touch" if is_exec else "A1-exec", "x", "", None):
                self.assertEqual(self.runs(spec_id, lambda c: c.update(spec_id=key)), plain)
                # The block that would fit the key does not fit the run.
                self.stops(spec_id, lambda c: c.update(
                    spec_id=key, manifest_fields=None if is_exec else fields))
            self.assertEqual(self.runs(spec_id, lambda c: c.pop("spec_id")), plain)

    def test_no_block_may_be_missing(self):
        for spec_id in SPEC_IDS:
            for name in ("fixed", "settings", "manifest_fields"):
                self.stops(spec_id, lambda c: c.pop(name))

    def test_before_a_refusal(self):
        for spec_id in SPEC_IDS:
            for change in (lambda c: c.update(manifest_fields=[]),
                           lambda c: c.pop("manifest_fields")):
                self.stops(spec_id, change, overrides={"equity_rule": "x"})


if __name__ == "__main__":
    unittest.main()
