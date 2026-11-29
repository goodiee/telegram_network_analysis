from pathlib import Path
import json
import itertools
import math
import pandas as pd
import networkx as nx
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'results/community_validation'
OUT.mkdir(parents=True, exist_ok=True)
nodes = pd.read_csv(ROOT / 'data/single_seed_bfs/nodes.csv', dtype={'id': str})
edges = pd.read_csv(ROOT / 'data/single_seed_bfs/edges.csv', dtype={'source': str, 'target': str})
g = nx.from_pandas_edgelist(edges, 'source', 'target', 'weight', create_using=nx.DiGraph)
g.add_nodes_from(nodes.id)
u = nx.Graph()
u.add_nodes_from(g)
for a, b, d in g.edges(data=True):
    u.add_edge(a, b, weight=u.get_edge_data(a, b, {}).get('weight', 0) + d['weight'])
parts = {
    'Louvain': nx.community.louvain_communities(u, weight='weight', seed=42),
    'Label propagation': list(nx.community.asyn_lpa_communities(u, weight='weight', seed=42)),
    'Greedy modularity': list(nx.community.greedy_modularity_communities(u, weight='weight')),
}
try:
    import igraph as ig
    import leidenalg
except ImportError:
    print('Leiden skipped: install igraph and leidenalg to include it.')
else:
    ids = list(u)
    index = {v: i for i, v in enumerate(ids)}
    graph = ig.Graph(n=len(ids), edges=[(index[a], index[b]) for a,b in u.edges()])
    graph.es['weight'] = [d['weight'] for _,_,d in u.edges(data=True)]
    partition = leidenalg.find_partition(graph, leidenalg.ModularityVertexPartition, weights='weight', seed=42)
    parts['Leiden'] = [{ids[i] for i in group} for group in partition]

def labels(groups):
    mapping = {v: i for i, group in enumerate(groups) for v in group}
    return [mapping[v] for v in nodes.id]

base = labels(parts['Louvain'])
rows = []
for name, groups in parts.items():
    rows.append({'algorithm': name, 'communities': len(groups), 'modularity': nx.community.modularity(u, groups, weight='weight'), 'ARI_vs_Louvain': adjusted_rand_score(base, labels(groups)), 'NMI_vs_Louvain': normalized_mutual_info_score(base, labels(groups))})
comparison = pd.DataFrame(rows)
comparison.to_csv(OUT / 'algorithm_comparison.csv', index=False)
pd.DataFrame({'id': nodes.id, **{name: labels(groups) for name,groups in parts.items()}}).to_csv(OUT / 'algorithm_partitions.csv', index=False)
metrics = {'reciprocity': nx.reciprocity(g), 'average_clustering_unweighted': nx.average_clustering(u), 'diameter_undirected': nx.diameter(u), 'average_path_length_undirected': nx.average_shortest_path_length(u), 'degree_assortativity_undirected': nx.degree_assortativity_coefficient(u)}
pd.DataFrame(metrics.items(), columns=['metric','value']).to_csv(OUT / 'network_properties.csv', index=False)
print(comparison.to_string(index=False))
print(metrics)
