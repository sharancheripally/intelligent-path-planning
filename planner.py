import heapq
import random

def neighbors(p, grid):
    for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
        x,y=p[0]+dx,p[1]+dy
        if 0<=y<len(grid) and 0<=x<len(grid[0]) and not grid[y][x]:
            yield x,y

def path(parent, goal):
    out=[]
    while goal is not None:
        out.append(goal)
        goal=parent[goal]
    return out[::-1]

def search(grid,start,goal,astar=True):
    def h(p):
        return (abs(p[0]-goal[0])+abs(p[1]-goal[1])) if astar else 0
    q=[(h(start),0,start)]
    cost={start:0}
    parent={start:None}
    while q:
        _,g,p=heapq.heappop(q)
        if g!=cost[p]: continue
        if p==goal: return path(parent,p)
        for n in neighbors(p,grid):
            if g+1<cost.get(n,float("inf")):
                cost[n]=g+1
                parent[n]=p
                heapq.heappush(q,(g+1+h(n),g+1,n))
    return []

def rrt(grid,start,goal,iterations=5000,seed=42):
    rng=random.Random(seed)
    parent={start:None}
    for _ in range(iterations):
        target=goal if rng.random()<.15 else (rng.randrange(len(grid[0])),rng.randrange(len(grid)))
        near=min(parent,key=lambda p: (p[0]-target[0])**2+(p[1]-target[1])**2)
        choices=[p for p in neighbors(near,grid) if p not in parent]
        if not choices: continue
        n=min(choices,key=lambda p:(p[0]-target[0])**2+(p[1]-target[1])**2)
        parent[n]=near
        if n==goal: return path(parent,n)
    return []
