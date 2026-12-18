import heapq,math
def analyze(data):
    nodes=set(data["nodes"]);start=data["start"];end=data["end"]
    if start not in nodes or end not in nodes:raise ValueError("Unknown route endpoint")
    speed=data.get("walking_mps",1.2)
    if not isinstance(speed,(int,float)) or not math.isfinite(speed) or speed<=0:raise ValueError("Walking speed must be positive")
    closed={frozenset(pair) for pair in data.get("closed",[])}
    graph={n:[] for n in nodes}
    for edge in data["edges"]:
        a,b=edge["from"],edge["to"];distance=edge["meters"]
        if a not in nodes or b not in nodes or not isinstance(distance,(int,float)) or not math.isfinite(distance) or distance<=0:raise ValueError("Invalid edge")
        if frozenset((a,b)) in closed or (data.get("accessible") and not edge["accessible"]):continue
        graph[a].append((b,distance));graph[b].append((a,distance))
    distances={start:0};previous={};queue=[(0,start)]
    while queue:
        cost,node=heapq.heappop(queue)
        if cost!=distances[node]:continue
        if node==end:break
        for neighbor,meters in graph[node]:
            new=cost+meters
            if new<distances.get(neighbor,float("inf")):
                distances[neighbor]=new;previous[neighbor]=(node,meters);heapq.heappush(queue,(new,neighbor))
    if end not in distances:return {"summary":"No route satisfies the selected constraints.","rows":[],"metrics":{"reachable":False},"actionable":1}
    path=[];node=end
    while node!=start:
        parent,meters=previous[node];path.append((parent,node,meters));node=parent
    rows=[{"step":i,"from":a,"to":b,"meters":meters,"seconds":round(meters/speed)} for i,(a,b,meters) in enumerate(reversed(path),1)]
    return {"summary":f"Shortest available route from {start} to {end}.","rows":rows,"metrics":{"distance_m":distances[end],"estimated_seconds":round(distances[end]/speed),"steps":len(rows)},"actionable":0}
