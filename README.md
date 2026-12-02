# Cell–cell communication result reporting

Quality control and visualization of **precomputed** communication summaries. This workflow focuses on reliable table handling and transparent presentation of directional group-to-group scores.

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

This is a downstream reporting utility, not a NicheNet reimplementation or a ligand–target inference engine. The original research-specific inputs, interaction resources and results are not included. Scores from different upstream models or experiments should not be interpreted as directly comparable without validation.

## Development history

The underlying research workflow predates this public repository. Related original analysis scripts in the HPC source archive have recorded last-modified dates of **November 4, 2026**. The portable implementation, synthetic demonstration and documentation were prepared for public release on **December 2, 2026**. Git commits record the portfolio publication and refactoring rather than the dates of the original research. Archive timestamps indicate recorded source-file modification dates, not a complete version history.
