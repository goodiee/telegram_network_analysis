
# Hidden Information Communities in Telegram

A Network Analysis of Channel Interactions

## Overview

This project investigates how Telegram channels form information communities through message forwarding. The study examines network structure, channel centrality, community formation and the relationship between network communities and channel attributes.

TGDataset was selected because it contains real message forwarding relationships between Telegram channels, allowing information communities to be studied through observed interactions. It also provides channel attributes and language and topic labels for additional analysis.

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

Single-seed BFS was selected because it produced a connected network with sufficient forwarding relationships for structural analysis. The selection was based on network properties rather than community detection results.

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

All numerical experiments, results and interpretations are presented in `network_analysis.ipynb`.

## Results

### Sampling Comparison

| Method | Nodes | Edges | Components |
| --- | ---: | ---: | ---: |
| Single-seed BFS | 80 | 409 | 1 |
| Multi-seed BFS | 80 | 115 | 4 |
| Random sampling | 80 | 2 | 78 |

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

Louvain achieved the highest modularity among the three evaluated algorithms on the selected weighted network.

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

The comparison between weighted and unweighted networks showed that forwarding frequency influences the detected community structure.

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

The visualization is available at:

`results/figures/interactive_network.html`

Open the HTML file in a web browser to explore the network.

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
        visualize_network.py

    results/
        tables/
        figures/
            interactive_network.html
        community_validation/

    reports/
        proposal.pdf
        Telegram_Report_Maksym_Bondar.pdf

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

The notebook contains the main network analysis, community detection, attribute-based clustering, dimensionality reduction and additional validation experiments.

The processed datasets are included in the repository. The original Telegram archive is not required to reproduce the analysis.

To reproduce the sampling comparison:

```bash
python scripts/compare_samples.py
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

The analysis uses a single historical TGDataset archive rather than the complete Telegram dataset.

The selected network favors connected channels located near a high-degree seed and is not representative of the entire Telegram network. This selection may influence network density, centrality measures, community structure and attribute associations.

Language labels are available for 77 of 80 channels, while topic labels are available for 56 channels.

The observed associations do not establish causality. Community stability was evaluated on the selected network rather than across different network samples.

## Data Source

- Dataset: https://doi.org/10.5281/zenodo.7640712
- Source repository: https://github.com/SystemsLab-Sapienza/TGDataset
