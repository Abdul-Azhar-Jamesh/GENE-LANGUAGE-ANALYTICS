import ast
from contextlib import redirect_stdout
import io
from collections import Counter
from itertools import product
import json
import os
from pathlib import Path
import random
import re
import tempfile
import unittest

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def source(name):
    notebook = json.loads((ROOT / name).read_text(encoding="utf8"))
    return "\n".join("".join(cell["source"]) for cell in notebook["cells"] if cell["cell_type"] == "code")


class NotebookTests(unittest.TestCase):
    def test_classifier_runs_from_an_empty_directory(self):
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        previous = Path.cwd()
        with tempfile.TemporaryDirectory() as directory:
            try:
                os.chdir(directory)
                with redirect_stdout(io.StringIO()):
                    exec(compile(source("notebooks/exon_intron_classifier.ipynb"), "notebooks/exon_intron_classifier.ipynb", "exec"), {"__name__": "__main__"})
                data = Path("labeled_data.fasta").read_text()
                self.assertEqual(data.count(">Exon_"), 20)
                self.assertEqual(data.count(">Intron_"), 20)
            finally:
                plt.close("all")
                os.chdir(previous)

    def test_ambiguous_bases_do_not_create_artificial_kmers(self):
        code = ast.parse(source("notebooks/exon_intron_classifier.ipynb"))
        functions = ast.Module(body=[node for node in code.body if isinstance(node, ast.FunctionDef)], type_ignores=[])
        scope = {"Counter": Counter, "product": product, "pd": pd, "re": re, "rng": random.Random(42)}
        exec(compile(functions, "notebook-functions", "exec"), scope)
        features = scope["extract_kmer_features"](["AANCC"], 3)
        self.assertTrue((features.iloc[0] == 0).all())
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.fasta"
            path.write_text(">unlabeled\nACGT\n")
            with self.assertRaisesRegex(ValueError, "Exon or Intron"):
                scope["load_and_label_fasta"](path)

    def test_exploration_counts_original_bases(self):
        code = ast.parse(source("notebooks/kmer_exploration.ipynb"))
        start = next(i for i, node in enumerate(code.body) if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "base_counts" for t in node.targets))
        scope = {"Counter": Counter, "sequences": ["AAAC"]}
        exec(compile(ast.Module(body=code.body[start:start + 2], type_ignores=[]), "base-counts", "exec"), scope)
        self.assertEqual(scope["base_counts"], Counter(A=3, C=1))


if __name__ == "__main__":
    unittest.main()
