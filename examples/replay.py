"""Synthetic case study. All amounts are arbitrary units and all times are integers."""
from dataclasses import dataclass
import networkx as nx
from sklearn.metrics import average_precision_score, roc_auc_score

@dataclass(frozen=True)
class Event:
    time: int
    seen: int
    card: str
    device: str
    score: float
    fraud: int
    resolved: int

history = [
    Event(1,1,"A","d1",.95,1,4),
    Event(2,2,"B","d1",.25,0,7),
    Event(3,3,"C","d2",.20,1,12),
    Event(4,11,"D","d1",.55,1,15),
    Event(5,5,"B","d1",.22,0,9),
]
batch = [
    Event(10,10,"E","d3",.99,0,14),
    Event(10,10,"E","d3",.98,0,14),
    Event(10,10,"F","d1",.93,1,16),
    Event(10,10,"G","d2",.92,0,17),
    Event(10,10,"H","d1",.85,1,18),
    Event(10,10,"I","d4",.15,0,14),
]

def snapshot(events, cutoff):
    g = nx.MultiGraph()
    seeds = set()
    for e in events:
        if max(e.time,e.seen) >= cutoff:
            continue
        g.add_edge(e.card,e.device,time=e.time)
        if e.resolved < cutoff and e.fraud:
            seeds.add(e.card)
    return g,seeds

def exposure(g,seeds,device):
    cards=set(g[device]) if device in g else set()
    return len(cards & seeds)/(len(cards)+2)

def rank(events,graph=None):
    scores={}
    for e in events:
        bonus=0 if graph is None else .4*exposure(*graph,e.device)
        scores[e.card]=max(scores.get(e.card,0),e.score+bonus)
    return sorted(scores,key=lambda c:(-scores[c],c)),scores

def evaluate(events,result,asof,k):
    assert all(e.resolved<=asof for e in events), "labels still pending"
    order,scores=result
    assert 0<k<=len(order)
    positives={e.card for e in events if e.fraud}
    hits=len(positives.intersection(order[:k]))
    y=[int(c in positives) for c in order]
    s=[scores[c] for c in order]
    return dict(top=order[:k],precision=hits/k,recall=hits/len(positives) if positives else None,
                false_alerts=k-hits,AP=average_precision_score(y,s) if positives else None,
                AUC=roc_auc_score(y,s) if len(set(y))==2 else None)

if __name__=="__main__":
    graph=snapshot(history,10)
    g,seeds=graph
    assert g.degree("d1")==3 and len(g["d1"])==2 and seeds=={"A"} and "D" not in g
    assert exposure(g,seeds,"d1")==.25 and exposure(g,seeds,"d2")==0
    print("components",sorted(sorted(s) for s in nx.connected_components(g)))
    for features in (None,graph):
        result=rank(batch,features)
        metrics=evaluate(batch,result,20,2)
        print(metrics)
        assert metrics["top"]==(["E","F"] if features is None else ["F","E"])
    assert rank(batch,snapshot(history+batch,10))==rank(batch,graph)
    try:
        evaluate(batch,result,15,2)
    except AssertionError as exc:
        assert str(exc)=="labels still pending"
    else:
        raise AssertionError("immature labels accepted")
