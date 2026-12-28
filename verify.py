#!/usr/bin/env python3
"""Primary verifier: enumerate every 6-term AP (a,d) in [1,N]."""
import json,sys
def check(N,s):
    assert s==sorted(set(s)) and all(1<=x<=N for x in s), "bad set"
    S=set(s); bad=[]
    for d in range(1,N):
        for a in range(1,N-5*d+1):
            if all(a+i*d in S for i in range(6)): bad.append((a,d))
    return bad
if __name__=="__main__":
    for fn in sys.argv[1:]:
        d=json.load(open(fn)); bad=check(d["N"],d["set"])
        assert d["size"]==len(d["set"]) and not bad, (fn,bad[:3])
        print(fn,"N",d["N"],"size",d["size"],"6AP-free OK",
              "prefixes",{n:sum(x<=n for x in d["set"]) for n in range(200,d["N"]+1,5)})
    # negative controls
    assert check(6,[1,2,3,4,5,6])==[(1,1)]
    assert check(11,[1,3,5,7,9,11])==[(1,2)]
    assert check(30,list(range(1,31)))  # many APs, must be detected
    print("negative controls PASS")
