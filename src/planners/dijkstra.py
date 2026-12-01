"""Dijkstra's algorithm on a weighted grid (Week 4).

Like BFS, but the frontier is a priority queue ordered by cost-so-far, so it
handles cells that cost more to enter. Guarantees a lowest-cost path.
"""

from __future__ import annotations

import heapq

from src.grid.grid import neighbors


def cost(grid, a, b):
    """Cost to move from cell a to neighbor b.

    Start with 1.0 for 4-connected moves. For 8-connected, diagonal moves
    should cost sqrt(2). You can extend this later for weighted terrain.
    """
    return 1.0

def reconstruct_path(came_from, goal):
  path=[]
  current=goal
  while current is not None:
    path.append(current)
    current=came_from[current]

  path.reverse()
  return path

def dijkstra(grid, start, goal, connectivity=4):
  frontier=[]
  heapq.heappush(frontier,(0,start)) #dq sorts cells by cost to reach, cheap on top
  came_from={start: None}
  cost_so_far={start:0} #track cost to reach a cell
  while frontier:
    current_cost, current=heapq.heappop(frontier) 
    if current_cost>cost_so_far[current]: #only explore if new path can be cheaper than recorded path
      continue

    if current==goal:
      return reconstruct_path(came_from, goal)
    for next_cell in neighbors(grid, current, connectivity):
      new_cost=cost_so_far[current]+cost(grid, current, next_cell) #find cost of getting to neighbouring cells

      if next_cell not in cost_so_far or new_cost< cost_so_far[next_cell]: #add new path if previously unexplored, or cheaper
        cost_so_far[next_cell]=new_cost
        came_from[next_cell]=current
        heapq.heappush(frontier,(new_cost,next_cell))
  return None


def dijkstra_benchmark(grid, start, goal, connectivity=4): #for benchmark, with extra nodes expanded
  nodes_expanded=0
  frontier=[]
  heapq.heappush(frontier,(0,start))
  came_from={start: None}
  cost_so_far={start:0}
  while frontier:
    current_cost, current=heapq.heappop(frontier)
    if current_cost>cost_so_far[current]:
      continue
    nodes_expanded+=1
    if current==goal:
      return reconstruct_path(came_from, goal),nodes_expanded
    for next_cell in neighbors(grid, current, connectivity):
      new_cost=cost_so_far[current]+cost(grid, current, next_cell)

      if next_cell not in cost_so_far or new_cost< cost_so_far[next_cell]:
        cost_so_far[next_cell]=new_cost
        came_from[next_cell]=current
        heapq.heappush(frontier,(new_cost,next_cell))
  return None,nodes_expanded

