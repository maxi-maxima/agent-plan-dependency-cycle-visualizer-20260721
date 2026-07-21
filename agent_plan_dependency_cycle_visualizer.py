#!/usr/bin/env python
import argparse,json,sys
from collections import defaultdict,deque

def load(path):
    data=json.load(open(path,encoding='utf-8'))
    return data.get('tasks',data)

def analyze(tasks):
    names={t['id'] for t in tasks}; deps={t['id']:set(t.get('depends_on',[])) for t in tasks}
    missing=sorted((n,d) for n,ds in deps.items() for d in ds if d not in names)
    indeg={n:0 for n in names}; graph=defaultdict(list)
    for n,ds in deps.items():
        for d in ds:
            if d in names: graph[d].append(n); indeg[n]+=1
    q=deque([n for n,v in indeg.items() if v==0]); order=[]
    while q:
        n=q.popleft(); order.append(n)
        for m in graph[n]:
            indeg[m]-=1
            if indeg[m]==0:q.append(m)
    cyclic=sorted([n for n,v in indeg.items() if v>0])
    return order, cyclic, missing, deps

def mermaid(deps):
    lines=['flowchart TD']
    for n,ds in deps.items():
        if not ds: lines.append(f'  {n}["{n}"]')
        for d in ds: lines.append(f'  {d} --> {n}')
    return '\n'.join(lines)

def main(argv=None):
    p=argparse.ArgumentParser(description='Detect dependency cycles in AI agent plans')
    p.add_argument('plan'); p.add_argument('--mermaid',action='store_true')
    a=p.parse_args(argv); tasks=load(a.plan); order,cyclic,missing,deps=analyze(tasks)
    if missing:
        print('Missing dependencies: '+', '.join(f'{n}->{d}' for n,d in missing))
    if cyclic:
        print('Cycle detected: '+ ' -> '.join(cyclic+[cyclic[0]]))
    else: print('No cycles. Execution order: '+', '.join(order))
    if a.mermaid: print('\n'+mermaid(deps))
    return 2 if cyclic or missing else 0
if __name__=='__main__': sys.exit(main())
