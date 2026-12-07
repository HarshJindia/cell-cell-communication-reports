# Cell–cell communication result reporting

This workflow takes an existing communication summary table and checks it before making a heatmap. It uses precomputed scores, rather than running the upstream analysis again.

![Synthetic communication summary](examples/output/overview.svg)

*Synthetic illustration using arbitrary group labels; no published or unpublished biological results are represented.*

## What the code does

- Validate a summary table with `sender`, `receiver`, and `score` columns.
- Detect duplicate sender–receiver rows and nonfinite measurements.
- Preserve unobserved pairs as missing instead of treating them as zero.
- Produce a labeled heatmap and an aligned coverage table for reporting.

## Quick start

```bash
git clone https://github.com/HarshJindia/cell-cell-communication-reports.git
cd cell-cell-communication-reports
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests -v
python run_demo.py
```

`communication.py` accepts an already-computed group-level result table, such as summaries exported from upstream communication analysis. `run_demo.py` creates an illustrative table, matrix, coverage table and figure.

## Scope

The code is for reporting existing results. It does not infer interactions or implement NicheNet. The example uses simulated group labels; the original research inputs, resources and results are not included. Scores from different experiments or upstream methods need to be checked before comparing them.

## Source notes

This example was adapted from earlier HPC workflows and uses public or simulated inputs. The [source history](historical-source/README.md) records the original file timestamps; Git commits record the public release.
