# Recommendations through shared items

Which map or GIS lesson should a learner try next? Trace short paths from a learner through shared lessons to other learners and back to unseen material.

With two suggestions per learner, the example obtains a hit rate of 50.0%. Learner F shares no history with peers and receives no recommendations.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python recommend.py
python recommend.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](recommend.py) · [Tests](test_recommend.py)

## How it works

Each list gives ordered unique interactions. Remove the last item from every learner before building a binary user-item graph. Cosine similarity weights shared neighbors. Sum those weights for unseen lessons, breaking ties by lesson name. Evaluate held-out hits and reciprocal rank at K across all learners, including disconnected profiles.

## Interpretation and limits

The fixture is fictional. The split tests within-user order rather than a synchronized global cutoff. Use timestamps and a popularity baseline before evaluating a live catalog. The method abstains when no neighbors overlap.

Author · Cedric Singa
