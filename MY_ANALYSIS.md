# My first analysis

**Name:** Nathalie Moussa

**Date:** 2027-01-01

## What the script does
The script reads synthetic read counts for 10 genes in 6 samples (`data/example_counts.csv`) and the group of each sample, control or treated (`data/samples.csv`). It calculates the mean count of each gene in the control and treated groups, and the log2 fold change (treated vs control). It prints the table, sorted by fold change, and saves it as `results_summary.csv`.

## What I found
- The gene with the largest increase in the treated samples is: **MYC** (log2 fold change +1.16; mean count 532.3 → 1186.0).
- The gene with the largest decrease is: **CDKN2A** (log2 fold change −1.30; mean count 91.7 → 37.3).

## How to run it
From the top folder of the repository:

    git clone https://github.com/drnathalie/my-first-analysis.git
    cd my-first-analysis
    python python/summary.py      # needs pandas; or: Rscript r/summary.R

## What I learned about GitHub
A template gives me my own copy with a fresh history, and `git clone` brings it to my computer. I also learned that a script needs the right environment: it failed in `base` because pandas was missing, and worked in my `bioai2027` environment.
