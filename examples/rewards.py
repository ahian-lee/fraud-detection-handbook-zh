"""Toy verifier and within-group advantages. No model, gradient or payment access."""
from statistics import fmean, pstdev
from case_review import review

# Synthetic SFT targets are independently specified. {} denotes abstention.
gold = [("F",10,{"claim":"shared_device","refs":["E1","E2"]}),
        ("F",8,{})]
def score(case, cutoff, target, proposed):
    if not proposed:
        return -1 if target else 1
    supported = review(proposed,case,cutoff).startswith("设备存在")
    return 2 if supported and proposed==target else -2

def advantages(scores):
    return [(s-fmean(scores))/(pstdev(scores) or 1.) for s in scores]

if __name__ == "__main__":
    correct = gold[0][2]
    fake = dict(correct,refs=["E1","E4"])
    policies={"grounded":[correct,{}],"invent":[fake,fake],"always_defer":[{},{}]}
    totals={k:0 for k in policies}
    for i,(case,t,target) in enumerate(gold):
        rewards=[score(case,t,target,p[i]) for p in policies.values()]
        for k,r in zip(policies,rewards):
            totals[k]+=r
        print("time",t,"rewards",rewards,"advantages", [round(a,3) for a in advantages(rewards)])
    assert totals=={"grounded":3,"invent":-4,"always_defer":0}
    assert advantages([1,1,1])==[0,0,0]
    assert score("F",8,{},correct)==-2
    print(totals)
