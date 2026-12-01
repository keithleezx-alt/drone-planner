"""Breadth-First Search on a grid (Week 4).

BFS explores the grid level by level. On an unweighted grid it finds the
shortest path in number of steps. This is your first search algorithm and the
foundation for Dijkstra and A*.
"""

from __future__ import annotations

from collections import deque

from src.grid.grid import neighbors

def reconstruct_path(came_from, goal):
  path=[]
  current=goal
  while current is not None:
    path.append(current)
    current=came_from[current]

  path.reverse()
  return path

def bfs(grid, start, goal, connectivity=4):
  frontier=deque([start]) #start explorig with start
  came_from={start:None} #track came from which cell
  while frontier: #explore when frontier not empty
    current=frontier.popleft() 
    if current==goal:
      return reconstruct_path (came_from, goal)
    for next_cell in neighbors(grid, current, connectivity): #find neighbouring cells of current
      if next_cell not in came_from:
        came_from[next_cell]=current
        frontier.append(next_cell) #put unexplored cells into frontier to be explored
  return None


def bfs_benchmark(grid, start, goal, connectivity=4): #just for benchmark, return extra nodes expanded
  nodes_expanded=0
  frontier=deque([start])
  came_from={start:None}
  while frontier:
    current=frontier.popleft()
    nodes_expanded+=1
    if current==goal:
      return reconstruct_path (came_from, goal),nodes_expanded
    for next_cell in neighbors(grid, current, connectivity):
      if next_cell not in came_from:
        came_from[next_cell]=current
        frontier.append(next_cell)
  return None,nodes_expanded

  
