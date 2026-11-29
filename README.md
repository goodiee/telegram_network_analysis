# Hidden Information Communities in Telegram

A Network Analysis of Channel Interactions

Maksym Bondar, Vytautas Magnus University, 2026

## Overview

This project investigates how Telegram channels form information communities through message forwarding. The analysis uses a historical TGDataset archive containing 15,979 channels and 112,196 distinct internal directed edges. The selected network contains 80 channels, 409 directed edges and 8,672 forwarding events.

## Methods

Three sampling strategies were compared before selecting the connected single seed BFS sample. Network centrality, weighted Louvain, Spearman correlation, K means, PCA and t-SNE were used for the main analysis. Community validation includes label permutation tests, 100 Louvain runs and a comparison of weighted and unweighted networks.

## Results

| Measure | Value |
| --- | ---: |
| Louvain communities | 8 |
| Modularity | 0.4117 |
| Language NMI | 0.4633 |
| Topic NMI | 0.2725 |
| Mean pairwise stability ARI | 0.8278 |
| Weighted versus unweighted ARI | 0.2961 |
| K means clusters | 4 |
| Community versus cluster ARI | 0.0075 |

Language and topic were associated with community membership in permutation tests. Numerical channel attributes alone did not reproduce the network communities under the selected clustering method.

## Repository structure

```text
network_analysis.ipynb
data/
    archive_network/
    single_seed_bfs/
    multi_seed_bfs/
    random_sampling/
    sampling_comparison.csv
scripts/
    extract_network.py
    compare_samples.py
    validate_communities.py
results/
    tables/
    figures/
    community_validation/
reports/
    proposal.pdf
    final_report.pdf
requirements.txt
```

## Reproduction

Run the following commands from the repository root.

```bash
python -m pip install -r requirements.txt
python -m jupyter notebook
```

Open `network_analysis.ipynb` and run all cells. The processed data are included. The raw archive is not required for the notebook.

To regenerate the samples:

```bash
python scripts/compare_samples.py
```

To repeat the community validation after running the notebook:

```bash
python scripts/validate_communities.py .
```

To regenerate the processed archive, obtain TGDataset_4.tar.gz and the upstream label mapping files.

```bash
python scripts/extract_network.py --archive "path/to/TGDataset_4.tar.gz" --labels "path/to/labeled_data"
python scripts/compare_samples.py
```

## Limitations

The sample favors connected channels near a central seed and is not representative of all Telegram channels. Language and topic labels are incomplete. Associations do not establish causality. Stability was evaluated on a single network.

## Data source

TGDataset: https://doi.org/10.5281/zenodo.7640712

Source repository: https://github.com/SystemsLab-Sapienza/TGDataset

Review the upstream data redistribution conditions before publishing the processed data. The original archive is not included.

## Additional analysis

Run `python scripts/compare_communities.py` to compare weighted community algorithms and calculate network properties. Leiden is optional and requires `igraph` and `leidenalg`. Run `python scripts/visualize_network.py` to generate the interactive HTML network in `results/figures/interactive_network.html`.
