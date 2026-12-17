import argparse,heapq,json
EDGES=[('A101','Hall',30,True),('Hall','Library',50,True),('A101','Stairs',10,False),('Stairs','Library',20,False),('Hall','Lab',40,True)]
def route(start,end,accessible=False):
    graph={}
    for a,b,c,ok in EDGES:
        if accessible and not ok:continue
        graph.setdefault(a,[]).append((b,c));graph.setdefault(b,[]).append((a,c))
    pending=[(0,start,[])];seen=set()
    while pending:
        cost,n,path=heapq.heappop(pending)
        if n in seen:continue
        seen.add(n);path=path+[n]
        if n==end:return {'meters':cost,'route':path}
        for other,dist in graph.get(n,[]):heapq.heappush(pending,(cost+dist,other,path))
    return {'route':None}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('start');p.add_argument('end');p.add_argument('--accessible',action='store_true');a=p.parse_args();print(json.dumps(route(a.start,a.end,a.accessible),indent=2))
