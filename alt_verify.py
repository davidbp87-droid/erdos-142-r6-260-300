#!/usr/bin/env python3
"""Independent verifier: pair (first,last) enumeration, d=(last-first)/5."""
import json,sys
def check(N,s):
    S=set(s); bad=[]
    for i,a in enumerate(s):
        for b in s[i+1:]:
            if (b-a)%5==0:
                d=(b-a)//5
                if d>0 and all(a+j*d in S for j in range(6)): bad.append((a,d))
    return bad
if __name__=="__main__":
    for fn in sys.argv[1:]:
        d=json.load(open(fn)); bad=check(d["N"],d["set"])
        assert not bad,(fn,bad[:3]); print(fn,"alt OK size",len(d["set"]))
    assert check(11,[1,3,5,7,9,11])==[(1,2)]
    # mutation control: planted AP inside a larger set must be caught
    assert (2,3) in check(30,[2,5,8,11,14,17,29])
    print("alt negative controls PASS")
