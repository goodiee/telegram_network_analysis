import argparse
import json
import random
from pathlib import Path
import networkx as nx
import pandas as pd

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--root', type=Path, default=Path('data'))
    p.add_argument('--size', type=int, default=80)
    p.add_argument('--seed', type=int, default=42)
    a = p.parse_args()
    nodes = pd.read_csv(a.root / 'archive_network/nodes.csv', dtype={'id': str})
    edges = pd.read_csv(a.root / 'archive_network/edges.csv', dtype={'source': str, 'target': str})
    G = nx.from_pandas_edgelist(edges, 'source', 'target', 'weight', create_using=nx.DiGraph)
    G.add_nodes_from(nodes.id)
    component = max(nx.weakly_connected_components(G), key=len)
    L = G.subgraph(component).copy()
    U = L.to_undirected()
    if not 4 <= a.size <= len(L):
        raise ValueError('Invalid sample size')
    start = max(L, key=L.degree)
    single = list(nx.bfs_tree(U, start))[:a.size]
    seeds = [start]
    distances = nx.single_source_shortest_path_length(U, start)
    while len(seeds) < 4:
        new = max((n for n in U if n not in seeds), key=lambda n: (distances[n], U.degree(n), n))
        seeds.append(new)
        d = nx.single_source_shortest_path_length(U, new)
        distances = {n: min(distances[n], d[n]) for n in U}
    selected = set(seeds)
    queues = [iter(nx.bfs_tree(U, s, sort_neighbors=sorted)) for s in seeds]
    while len(selected) < a.size:
        for q in queues:
            for n in q:
                if n not in selected:
                    selected.add(n)
                    break
            if len(selected) == a.size:
                break
    random_nodes = random.Random(a.seed).sample(sorted(L), a.size)
    samples = {'single_seed_bfs': single, 'multi_seed_bfs': sorted(selected), 'random_sampling': random_nodes}
    rows = []
    for name, ids in samples.items():
        H = G.subgraph(ids)
        N = nodes[nodes.id.isin(ids)].copy()
        E = edges[edges.source.isin(ids) & edges.target.isin(ids)]
        dest = a.root / name
        dest.mkdir(parents=True, exist_ok=True)
        N.to_csv(dest / 'nodes.csv', index=False, encoding='utf-8-sig')
        E.to_csv(dest / 'edges.csv', index=False, encoding='utf-8-sig')
        sizes = sorted(map(len, nx.weakly_connected_components(H)), reverse=True)
        row = dict(method=name, nodes=len(H), edges=H.number_of_edges(), forwarding_events=int(E.weight.sum()), density=nx.density(H), components=len(sizes), largest_component=sizes[0], isolates=nx.number_of_isolates(H), mean_degree=2 * H.number_of_edges() / len(H), median_subscribers=N.subscribers.median(), median_activity=N.activity.median(), language_coverage=N.language.notna().mean(), topic_coverage=N.topic.notna().mean(), distinct_language_labels=N.language.nunique(), distinct_topic_labels=N.topic.nunique())
        rows.append(row)
        (dest / 'selection.json').write_text(json.dumps({'method': name, 'seed_nodes': seeds if name == 'multi_seed_bfs' else [start] if name == 'single_seed_bfs' else [], 'random_seed': a.seed, 'selected_ids': list(ids), 'parent_component_size': len(L)}, indent=2), encoding='utf-8')
    result = pd.DataFrame(rows)
    result.to_csv(a.root / 'sampling_comparison.csv', index=False, encoding='utf-8-sig')
    print(result.to_string(index=False))
    print('Selection rule: prefer a connected multi-seed sample with at least 80 edges; otherwise retain connected single-seed sample. Random sample is a diagnostic baseline. No selection using community detection results.')
if __name__ == '__main__':
    main()
