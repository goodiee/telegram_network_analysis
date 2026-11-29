# Hidden Information Communities in Telegram

## Overview

This project investigates how Telegram channels form information communities through message forwarding. The analysis uses a historical TGDataset archive containing 15,979 channels and 112,196 distinct internal directed edges. The selected network contains 80 channels, 409 directed edges and 8,672 forwarding events.

## Methods

Three sampling strategies were compared before selecting the connected single-seed BFS sample. Network centrality, weighted Louvain community detection, Spearman correlation, K-means clustering, PCA and t-SNE were used for the main analysis.

Additional experiments include language and topic permutation tests, community detection stability across 100 different random seeds, and a comparison of weighted and unweighted Louvain partitions.

## Results

| Measure | Value |
| --- | ---: |
| Louvain communities | 8 |
| Modularity | 0.4117 |
| Language NMI | 0.4633 |
| Language permutation test p-value | 0.0002 |
| Topic NMI | 0.2725 |
| Topic permutation test p-value | 0.0010 |
| Mean pairwise stability ARI | 0.8278 |
| Weighted versus unweighted partition ARI | 0.2961 |
| K-means clusters | 4 |
| Community versus cluster ARI | 0.0075 |

Language and topic showed statistically significant associations with community membership. Community detection demonstrated relatively high stability across different random seeds. Forwarding frequency influenced the resulting community structure.

Numerical channel attributes alone did not reproduce the network communities under the selected clustering method.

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

To regenerate the processed archive, obtain `TGDataset_4.tar.gz` and the original label mapping files.

```bash
python scripts/extract_network.py --archive "path/to/TGDataset_4.tar.gz" --labels "path/to/labeled_data"
python scripts/compare_samples.py
```

## Limitations

The sample favors connected channels near a central seed and is not representative of the entire Telegram network. Language labels are available for 77 of 80 channels, while topic labels are available for 56 channels. The observed associations do not imply causality. Community detection stability was evaluated on the selected network.

## Data source

TGDataset: https://doi.org/10.5281/zenodo.7640712

Source repository: https://github.com/SystemsLab-Sapienza/TGDataset

The original archive is not included. Use and redistribution of the processed data are subject to the original dataset conditions.
