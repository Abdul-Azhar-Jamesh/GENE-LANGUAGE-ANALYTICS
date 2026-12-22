# Gene Language Analytics

Two notebook experiments that describe DNA sequences with k-mer frequencies
(short DNA words of length k):

1. **Exploration** — count 3-mers in a FASTA file and plot the most frequent
   k-mers, base composition, and a word cloud.
2. **Classification** — tell exon and intron segments apart with XGBoost,
   using 3-mer and 4-mer frequency features.

> **Important:** the classifier runs on synthetic (made-up) data by default.
> Its score only shows the pipeline works end to end. It does **not** show
> real biological performance.

## Tech

Python, Jupyter, pandas, NumPy, scikit-learn, XGBoost, Matplotlib, Seaborn,
WordCloud

## Repository structure

```text
.
├── notebooks/
│   ├── kmer_exploration.ipynb        # Colab: upload FASTA, count k-mers, plot
│   └── exon_intron_classifier.ipynb  # XGBoost exon vs intron classifier
├── data/
│   ├── sequence.fasta                # Arabidopsis thaliana chromosome 3 (partial)
│   └── labeled_exon_intron.fasta     # 20 exon + 20 intron sequences (see Limits)
├── results/
│   └── kmer_frequencies.csv          # Saved 3-mer counts (see Limits)
├── docs/
│   └── presentations/
│       ├── intelligence-of-biological-systems-final.pptx  # (FINAL) deck, 14 slides
│       ├── intelligence-of-biological-systems.pptx        # earlier deck, 13 slides
│       └── intelligence-of-biological-systems-1.pptx      # earlier deck variant, 13 slides
├── tests/
│   └── test_notebooks.py
├── requirements.txt
├── requirements-tested.txt
├── .gitignore
└── README.md
```

## Run the classifier (synthetic demo)

```sh
python -m pip install -r requirements.txt
python -m jupyterlab
```

Open `notebooks/exon_intron_classifier.ipynb` and run all cells. The default
`DATA_MODE = "synthetic"` creates a seeded demo set (20 exon-like and 20
intron-like sequences, random seed 42), so no data files are needed. The
notebook writes `exEID_synthetic.fasta`, `intrEID_synthetic.fasta`, and
`labeled_data.fasta` in the working directory; these generated files are
git-ignored.

The synthetic exons and introns are deliberately different (GC bias 0.65 vs
0.35, lengths 120–180 vs 200–350), so a high score is expected and means
nothing biologically.

## Run the classifier on real data

Set `DATA_MODE = "real"` in the notebook and put two files in the working
directory:

- `exEID.fasta` — headers must contain the word `Exon`
- `intrEID.fasta` — headers must contain the word `Intron`

These files are not in this repository. Note that
`data/labeled_exon_intron.fasta` is not read by the notebook as-is; it would
first need to be split into the two files above.

## Run the exploration notebook

`notebooks/kmer_exploration.ipynb` is written for Google Colab: it calls
`google.colab.files.upload()`, so it does not run unchanged in local Jupyter.
Upload a FASTA file (for example `data/sequence.fasta`) when prompted. It
writes `clean_sequence.fasta` and `kmer_frequencies.csv` in the working
directory and shows a top-10 bar chart, a base-composition pie chart, and a
k-mer word cloud. Only windows made of A/C/G/T are counted; windows with
ambiguous bases (such as N) are skipped, and base percentages are computed
over A/C/G/T bases only.

## Checks

```sh
python -m unittest discover -s tests -v
```

The checks run the classifier notebook from an empty directory and cover
ambiguous bases, unlabeled FASTA headers, and base counting. Install the
dependencies first. `requirements-tested.txt` records the exact versions used
for the classifier and checks (Python 3.13.9); it does not include WordCloud
or JupyterLab, and the Colab exploration notebook was not run end to end in
that environment.

## Limits

- No real-data classification result is reported. Before quoting one, the
  data source and label definitions must be documented, and related sequences
  should be split by source so similar sequences do not leak between train
  and test.
- `data/sequence.fasta` is headed `NC_003074.8 Arabidopsis thaliana
  chromosome 3, partial sequence`, but where it was downloaded from and its
  licence are not recorded.
- The origin and label definitions of `data/labeled_exon_intron.fasta` are
  not documented.
- `results/kmer_frequencies.csv` was produced by an older version of the
  exploration notebook: it contains k-mers with ambiguous letters (for
  example `RGA`), which the current notebook skips. Regenerate it before
  using the numbers.
- Each notebook is a single code cell, so the steps cannot be run or tested
  separately.
- The three presentation decks in `docs/presentations/` are not duplicates:
  they differ in slide count and content, so all three are kept. The
  `-final` deck is the one originally marked "(FINAL)".
- No licence file is included yet.
