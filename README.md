
# Hidden Information Communities in Telegram

A Network Analysis of Channel Interactions

## Overview

This project investigates how Telegram channels form information communities through message forwarding. The study examines network structure, channel centrality, community formation and the relationship between network communities and channel attributes.

The analysis is based on a historical TGDataset archive containing 15,979 channels and 112,196 distinct internal directed edges.

The selected network contains:

- 80 Telegram channels
- 409 directed edges
- 8,672 forwarding events
- 14 channel attributes

## Methodology

Three sampling strategies were compared before selecting the final network:

- Single-seed breadth-first search (BFS)
- Multi-seed breadth-first search (BFS)
- Random sampling

The analysis includes:

- Global network properties
- Degree and weighted degree centrality
- Betweenness centrality
- PageRank and Reverse PageRank
- Louvain community detection
- Greedy Modularity and Label Propagation
- Spearman correlation analysis
- K-means clustering
- Principal Component Analysis (PCA)
- t-SNE dimensionality reduction
- Language and topic homogeneity analysis
- Permutation testing
- Community stability analysis across 100 random seeds
- Weighted and unweighted network comparison

## Results

### Network Properties

| Metric | Value |
| --- | ---: |
| Nodes | 80 |
| Directed edges | 409 |
| Forwarding events | 8,672 |
| Density | 0.0647 |
| Average degree | 10.2250 |
| Reciprocity | 0.1467 |
| Average clustering coefficient | 0.5890 |
| Network diameter | 2 |
| Average shortest path length | 1.8801 |
| Degree assortativity | -0.2660 |

### Community Detection

| Algorithm | Communities | Modularity | ARI vs. Louvain |
| --- | ---: | ---: | ---: |
| Louvain | 8 | 0.4117 | 1.0000 |
| Greedy Modularity | 6 | 0.4021 | 0.7264 |
| Label Propagation | 7 | 0.3473 | 0.3582 |

Louvain achieved the highest modularity among the three evaluated algorithms.

### Community Validation

| Metric | Value |
| --- | ---: |
| Language NMI | 0.4633 |
| Language permutation p-value | 0.0002 |
| Topic NMI | 0.2725 |
| Topic permutation p-value | 0.0010 |
| Mean pairwise stability ARI | 0.8278 |
| Weighted vs. unweighted ARI | 0.2961 |

The detected communities showed statistically significant associations with language and topic. Repeated Louvain runs demonstrated relatively stable community partitions on the selected network.

### Attribute-Based Clustering

| Metric | Value |
| --- | ---: |
| K-means clusters | 4 |
| Silhouette score | 0.3223 |
| Community vs. cluster ARI | 0.0075 |
| Community vs. cluster NMI | 0.1062 |
| PCA explained variance (2 components) | 77.49% |

Numerical channel attributes alone did not reproduce the network communities under the selected clustering method.

## Interactive Network Visualization

An interactive HTML visualization is included to explore Telegram channels and their forwarding relationships.

- Node color represents Louvain community membership.
- Node size represents PageRank.
- Edge width represents forwarding frequency.
- Edge direction represents information flow from source to recipient.
- Channel selection displays subscribers, language, topic and PageRank.
- Community filtering allows individual communities to be explored.

[Interactive network visualization](results/figures/interactive_network.html)

Open the HTML file in a web browser.

## Repository Structure

```text
telegram_network_analysis/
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
        compare_communities.py
        visualize_network.py

    results/
        tables/
        figures/
            interactive_network.html
        community_validation/

    reports/
        proposal.pdf
        final_report.pdf

    network_analysis.ipynb
    requirements.txt
    README.md
    .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/goodiee/telegram_network_analysis.git
cd telegram_network_analysis
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Reproduction

Start Jupyter Notebook:

```bash
python -m jupyter notebook
```

Open `network_analysis.ipynb` and run all cells.

The processed datasets are included in the repository. The original Telegram archive is not required to reproduce the main analysis.

To reproduce the sampling comparison:

```bash
python scripts/compare_samples.py
```

To reproduce the community validation experiments:

```bash
python scripts/validate_communities.py .
```

To compare community detection algorithms and calculate network properties:

```bash
python scripts/compare_communities.py
```

To generate the interactive network visualization:

```bash
python scripts/visualize_network.py
```

To reproduce the original data extraction using TGDataset:

```bash
python scripts/extract_network.py --archive "path/to/TGDataset_4.tar.gz" --labels "path/to/labeled_data"
python scripts/compare_samples.py
```

## Limitations

The selected network favors connected channels located near a central seed and is not representative of the entire Telegram network.

Language labels are available for 77 of 80 channels, while topic labels are available for 56 channels.

The observed associations do not establish causality. Community stability was evaluated on the selected network.

## Project Documentation

- [Project proposal](reports/proposal.pdf)
- [Final research report](reports/final_report.pdf)
- [Jupyter Notebook](network_analysis.ipynb)

## Data Source

TGDataset, Sapienza University of Rome.

- Dataset: https://doi.org/10.5281/zenodo.7640712
- Source repository: https://github.com/SystemsLab-Sapienza/TGDataset
