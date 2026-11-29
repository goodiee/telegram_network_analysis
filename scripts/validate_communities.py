from pathlib import Path
import sys, itertools
import numpy as np, pandas as pd, networkx as nx
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score
P = Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
O = P / 'results/community_validation'
O.mkdir(parents=True, exist_ok=True)
A = pd.read_csv(P / 'data/single_seed_bfs/nodes.csv', dtype={'id': str}).set_index('id')
E = pd.read_csv(P / 'data/single_seed_bfs/edges.csv', dtype={'source': str, 'target': str})
G = nx.from_pandas_edgelist(E, 'source', 'target', 'weight', create_using=nx.DiGraph)
G.add_nodes_from(A.index)
U = nx.Graph()
U.add_nodes_from(G)
for u, v, d in G.edges(data=True):
    U.add_edge(u, v, weight=U.get_edge_data(u, v, {}).get('weight', 0) + d['weight'])

def run(seed, w):
    g = nx.community.louvain_communities(U, weight=w, seed=seed)
    m = {v: i for i, s in enumerate(g) for v in s}
    return (g, np.array([m[v] for v in A.index]))
g, b = run(42, 'weight')
old = pd.read_csv(P / 'results/tables/channel_results.csv', dtype={'id': str}).set_index('id').loc[A.index, 'community']
assert adjusted_rand_score(old, b) == 1
rng = np.random.default_rng(42)
rows = []
for col in ['language', 'topic']:
    mask = A[col].notna().to_numpy()
    y = A[col].to_numpy()[mask]
    x = b[mask]
    obs = normalized_mutual_info_score(x, y)
    null = np.array([normalized_mutual_info_score(x, rng.permutation(y)) for _ in range(4999)])
    rows.append(dict(attribute=col, n=len(y), NMI=obs, null_mean=null.mean(), p=(1 + (null >= obs - 1e-12).sum()) / 5000))
    pd.crosstab(x, y).to_csv(O / f'{col}_composition.csv')
H = pd.DataFrame(rows)
H.to_csv(O / 'homogeneity.csv', index=False)
print(H.to_string(index=False))
parts = []
rows = []
for seed in range(100):
    g1, x = run(seed, 'weight')
    parts.append(x)
    rows.append(dict(seed=seed, communities=len(g1), modularity=nx.community.modularity(U, g1, weight='weight'), ARI_to_seed42=adjusted_rand_score(b, x)))
S = pd.DataFrame(rows)
S.to_csv(O / 'stability.csv', index=False)
pair = np.array([adjusted_rand_score(x, y) for x, y in itertools.combinations(parts, 2)])
print(S.describe().to_string())
print('pairwise ARI mean/min/median', pair.mean(), pair.min(), np.median(pair))
g2, c = run(42, None)
W = pd.DataFrame([dict(partition='weighted', communities=len(g), Q_weighted=nx.community.modularity(U, g, weight='weight'), Q_unweighted=nx.community.modularity(U, g, weight=None)), dict(partition='unweighted', communities=len(g2), Q_weighted=nx.community.modularity(U, g2, weight='weight'), Q_unweighted=nx.community.modularity(U, g2, weight=None))])
W.to_csv(O / 'weight_comparison.csv', index=False)
print(W.to_string(index=False))
print('ARI', adjusted_rand_score(b, c), 'NMI', normalized_mutual_info_score(b, c))
pd.DataFrame({'id': A.index, 'weighted': b, 'unweighted': c}).to_csv(O / 'weight_partitions.csv', index=False)
