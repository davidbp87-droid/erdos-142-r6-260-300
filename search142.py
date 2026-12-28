import sys,time,json
from ortools.sat.python import cp_model
def solve(N,target,timelimit,seedfile=None,workers=2):
    m=cp_model.CpModel(); x=[None]+[m.NewBoolVar(f"x{i}") for i in range(1,N+1)]
    for d in range(1,N):
        for a in range(1,N-5*d+1):
            m.Add(sum(x[a+i*d] for i in range(6))<=5)
    m.Add(x[1]==1)
    if target: m.Add(sum(x[1:])>=target)
    else: m.Maximize(sum((100000+(N-i))*x[i] for i in range(1,N+1)))
    if seedfile:
        s=json.load(open(seedfile))["set"]; ss=set(s)
        for i in range(1,N+1): m.AddHint(x[i],1 if i in ss else 0)
    solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=timelimit
    solver.parameters.num_search_workers=workers; solver.parameters.log_search_progress=True
    solver.parameters.random_seed=int(sys.argv[5]) if len(sys.argv)>5 else 1
    t0=time.time(); st=solver.Solve(m)
    print(f"N={N} target={target} status={st} time={time.time()-t0:.1f}",flush=True)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        sel=[i for i in range(1,N+1) if solver.Value(x[i])]
        print("size",len(sel),"set",sel,flush=True)
        json.dump({"k":6,"N":N,"size":len(sel),"set":sel},open(f"witness_{N}_{len(sel)}.json","w"))
        if not target: print("bound",solver.BestObjectiveBound())
if __name__=="__main__":
    solve(int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4] if len(sys.argv)>4 and sys.argv[4]!="-" else None)
