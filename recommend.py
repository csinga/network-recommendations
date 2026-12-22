"""Recommendations through shared items."""

from collections import Counter
from math import sqrt
from statistics import mean


def rank(graph,user,k):
    seen=set(graph[user])
    scores=Counter()
    for peer,items in graph.items():
        if peer==user or not items or not seen:
            continue
        overlap=len(seen & set(items))
        if not overlap:
            continue
        similarity=overlap/sqrt(len(seen)*len(items))
        for item in set(items)-seen:
            scores[item]+=similarity
    return sorted(scores,key=lambda item:(-scores[item],item))[:k]


def analyze(data):
    k=data["k"]
    if type(k)!=int or k<1 or not data["history"]:
        raise ValueError("Supply histories and positive k")
    train,targets={},{}
    for name,seq in data["history"].items():
        if len(seq)<2 or len(set(seq))!=len(seq):
            raise ValueError("Use at least two distinct items without repeats")
        train[name]=seq[:-1]
        targets[name]=seq[-1]
    top={person:rank(train,person,k) for person in train}
    rr=[1/(top[u].index(t)+1) if t in top[u] else 0 for u,t in targets.items()]
    return {"recommendations":top,"targets":targets,
            "hit_rate":round(mean(float(r>0) for r in rr),4),
            "mean_reciprocal_rank":round(mean(rr),4)}

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
