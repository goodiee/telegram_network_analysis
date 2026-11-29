import argparse
import csv
import tarfile
from collections import Counter
from pathlib import Path
import ijson

def labels(path, delimiter, key, value):
    if not path.exists():
        print(f'Optional labels missing: {path}')
        return {}
    result = {}
    with path.open(encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f, delimiter=delimiter):
            result.setdefault(str(row[key]), set()).add(row[value])
    return {k: '|'.join(sorted(v)) for k, v in result.items()}

def write(path, rows, fields):
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--archive', required=True)
    p.add_argument('--labels', type=Path, default=Path('labeled_data'))
    p.add_argument('--output', type=Path, default=Path('data/archive_network'))
    a = p.parse_args()
    a.output.mkdir(parents=True, exist_ok=True)
    lang = labels(a.labels / 'channel_to_language_mapping.csv', '\t', 'ch_id', 'language')
    topic = labels(a.labels / 'ch_to_topic_mapping.csv', ',', 'ch_ID', 'topic')
    channels, forwards = ({}, Counter())
    with tarfile.open(a.archive, 'r|gz') as tar:
        for member in tar:
            if not member.isfile() or not member.name.endswith('.json'):
                continue
            print(f'Processing {member.name}', flush=True)
            with tar.extractfile(member) as stream:
                for cid, channel in ijson.kvitems(stream, ''):
                    cid = str(cid)
                    if cid in channels:
                        raise ValueError(f'Duplicate channel ID: {cid}')
                    collections = [channel.get(k) or {} for k in ('text_messages', 'generic_media')]
                    activity = sum(map(len, collections))
                    count = 0
                    first = last = None
                    for collection in collections:
                        for msg in collection.values():
                            date = msg.get('date')
                            if date is not None:
                                date = float(date)
                                first = date if first is None else min(first, date)
                                last = date if last is None else max(last, date)
                            if msg.get('is_forwarded'):
                                count += 1
                                source = msg.get('forwarded_from_id')
                                if source is not None and str(source) != cid:
                                    forwards[str(source), cid] += 1
                    span = max(1, (last - first) / 86400) if first is not None else None
                    channels[cid] = dict(id=cid, username=channel.get('username') or '', title=channel.get('title') or '', subscribers=channel.get('n_subscribers'), verified=channel.get('verified'), activity=activity, creation_date=channel.get('creation_date'), first_message_date=first, last_message_date=last, messages_per_day=activity / span if span else None, forwarded_count=count, forwarding_ratio=count / activity if activity else None, language=lang.get(cid, ''), topic=topic.get(cid, ''))
            print(f'Channels: {len(channels)}', flush=True)
    if not channels:
        raise ValueError('No channels found')
    edges = [dict(source=s, target=t, weight=w) for (s, t), w in forwards.items() if s in channels and t in channels]
    write(a.output / 'nodes.csv', channels.values(), list(next(iter(channels.values()))))
    write(a.output / 'edges.csv', edges, ['source', 'target', 'weight'])
    print(f'Full archive: {len(channels)} channels, {len(edges)} internal directed edges')
if __name__ == '__main__':
    main()
