"""Rapidly-exploring Random Tree (Week 6).

Grid search doesn't scale to high dimensions or continuous space. RRT instead
grows a tree by randomly sampling points and steering toward them, quickly
covering free space. RRT* adds rewiring so the path quality improves over time.

Here we work in continuous 2D: a point is (x, y) as floats, and obstacles are
checked against the same 0/1 grid (a point is in collision if its cell is 1).
"""

from __future__ import annotations

import math
import random


def rrt(grid, start, goal, step=1.0, max_iters=5000, goal_bias=0.05):
    height=len(grid)
    width=len(grid[0])

    start=(float(start[0]),float(start[1]))
    goal=(float(goal[0]),float(goal[1]))

    def collision_free(point):
        x,y=point
        if not (0<=x<width and 0<=y<height): #ensure point is within grid in the first place
            return False
        return grid[int(y)][int(x)]==0 #check if cell free

    def edge_free(a,b):
        distance=math.dist(a,b)
        samples=max(1,math.ceil(distance/0.25))
        for i in range (samples+1):
            t=i/samples
            point=(a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])) #check if intervals along the edge is free, (but not cld have some thats obstacle but missed out)
            if not (collision_free(point)):
                return False
        return True

    if step<=0 or max_iters<0:
        raise ValueError("step must be positive and iterations non-negative")
    if not collision_free(start) or not collision_free(goal): #start and goal needs to be free
        return None 

    nodes=[start]
    parent={start:None}
    def reconstruct_path(node):
        path=[]
        while node is not None:
            path.append(node)
            node=parent[node]
        return list(reversed(path))

    if (start==goal):
        return [start]

    for _ in range(max_iters):
        if random.random()<goal_bias: #steer towards goal
            sample=goal
        else:
            sample=(random.uniform(0,width-1e-6),random.uniform(0,height-1e-6)) #give random point

        nearest=min(nodes,key=lambda node: math.dist(node,sample)) #find the nearest node from sample
        distance=math.dist(nearest,sample)
        if distance==0:
            continue

        travel=min(step,distance)
        new_node=(nearest[0]+(sample[0]-nearest[0])*travel/distance,nearest[1]+(sample[1]-nearest[1])*travel/distance)
        if not collision_free(new_node):
            continue
        if not edge_free(nearest,new_node):
            continue
        nodes.append(new_node) #make a new node toward sample from existing node
        parent[new_node]=nearest
        if math.dist(new_node,goal)<=step:
            if edge_free(new_node,goal):
                parent[goal]=new_node
                return reconstruct_path(goal)
    return None

def rrt_star(grid, start, goal, step=1.0, max_iters=5000, radius=2.0):
    """RRT* — like RRT but rewire nearby nodes to lower-cost parents.

    TODO (Week 6, stretch): implement after rrt() works.
    """
    raise NotImplementedError("Week 6 (stretch): implement rrt_star()")
