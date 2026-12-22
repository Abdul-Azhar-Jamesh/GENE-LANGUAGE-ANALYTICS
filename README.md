# Gene Language Analytics

Notebook experiments that represent DNA sequences by k-mer frequencies: exploring sequence composition with visualizations, and classifying exon vs intron segments with XGBoost on 3-mer/4-mer features.

## Tech

Python, Jupyter, XGBoost

## Notes

The default run is a seeded synthetic demo for checking the pipeline end to end. Synthetic accuracy does not show biological performance; a real labelled dataset is needed before quoting classification results.

---

Notebook experiments that represent DNA sequences using k-mer frequencies. One workflow explores sequence composition and visualizations; another attempts exon–intron classification with XGBoost.

## Workflows

| Notebook | Purpose |
| --- | --- |
| `gene language.ipynb` | Upload FASTA in Google Colab, preprocess sequences, export k-mer counts and generate visualizations |
| `final code.ipynb` | Load labeled sequences, extract 3-mer and 4-mer features, fit a classifier and report evaluation plots |

The repository also contains FASTA files, exported k-mer counts and presentation material. Dataset origin, sequence identifiers, licensing and label definitions still need documentation.

## Run

Create a Python environment (Python 3.11 or newer), then install the dependencies and launch Jupyter from this directory:

```sh
python -m pip install -r requirements.txt
python -m jupyterlab
```

For the exact classifier/check dependency versions used during maintenance, see `requirements-tested.txt`. The Colab exploration workflow was not run end to end in that environment.

Open `final code.ipynb` and run all cells. Its default `DATA_MODE = "synthetic"` produces a seeded, balanced demonstration dataset. This mode is explicitly labeled in the output and requires no external data files.

For real-data experiments, set `DATA_MODE = "real"` and supply `exEID.fasta` and `intrEID.fasta` in the working directory. Headers must contain Exon or Intron labels. The exploration notebook uses `google.colab.files.upload()` and is intended for Google Colab; select the FASTA file when prompted.

## Evaluation limits

Synthetic exon/intron examples deliberately have different GC biases and lengths. Synthetic accuracy does not establish real biological performance. Document real-data provenance and split related sequences by source before reporting biological results.

XGBoost uses unscaled k-mer features. Preprocessing no longer fits a scaler on held-out data. Ambiguous bases are retained as boundaries, windows crossing them are skipped, and composition is counted from original bases. Classification failures raise errors instead of silently ending a notebook run.

Outputs from the edited notebooks were cleared so stale plots and scores are not presented as current results. Existing data and presentation files are retained; generated synthetic FASTA files and notebook checkpoints are ignored.

## Checks

```sh
python -m unittest discover -s tests -v
```

The checks run classification from an empty directory and cover ambiguous bases, unlabeled FASTA headers and nucleotide composition. Install dependencies first.
