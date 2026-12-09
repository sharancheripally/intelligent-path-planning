from planner import search,rrt
from time import perf_counter
grid=[[0]*20 for _ in range(20)]
for y in range(19):
    grid[y][10]=1
for name,fn in [("A*",search),("Dijkstra",lambda g,s,t:search(g,s,t,False)),("RRT",rrt)]:
    t=perf_counter()
    route=fn(grid,(0,0),(19,19))
    print(name,len(route),perf_counter()-t)
grid[19][10]=1
grid[5][10]=0
print("Replanned:",search(grid,(0,0),(19,19)))
