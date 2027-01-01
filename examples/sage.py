"""GraphSAGE-style forward pass on synthetic data. No fitting, no production scores."""
from random import Random
import numpy as np
from replay import history, snapshot

def step(g, x, fanout, seed):
    # One simultaneous layer: queries always read the previous layer.
    rng = Random(seed)
    W = np.array([[1., 0., 2., 0.], [0., 1., 0., 1.]])
    out, sampled = {}, {}
    for v in sorted(g.nodes):
        candidates = sorted(set(g[v]) - {v})
        neighbors = rng.sample(candidates, min(fanout, len(candidates)))
        sampled[v] = neighbors
        mean = np.mean([x[u] for u in neighbors], axis=0) if neighbors else np.zeros(2)
        z = np.maximum(0, W @ np.r_[x[v], mean])
        out[v] = z / (np.linalg.norm(z) or 1.)
    return out, sampled

def run(events, cutoff=10, fanout=2):
    g, seeds = snapshot(events, cutoff)
    features = {v:np.array([float(v in seeds),1.]) for v in g}
    return step(g, features, fanout, 17)

if __name__ == "__main__":
    h, picked = run(history)
    assert set(picked["d1"]) == {"A","B"} and "D" not in h
    assert np.allclose(h["d1"], [1/np.sqrt(5),2/np.sqrt(5)])
    assert np.allclose(h["d2"], [0.,1.])
    assert np.allclose(run([e for e in history if e.card!="D"])[0]["d1"],h["d1"])
    assert len(run(history,fanout=1)[1]["d1"])==1
    g,seeds=snapshot(history,10)
    g.add_edge("d1","d1")
    g.add_node("isolated")
    x={v:np.array([float(v in seeds),1.]) for v in g}
    h2,_=step(g,x,2,17)
    assert np.allclose(h2["d1"],h["d1"]) and np.allclose(h2["isolated"],[0.,1.])
    print("d1",sorted(picked["d1"]),h["d1"],"d2",h["d2"])
