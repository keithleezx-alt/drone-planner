"""Breadth-First Search on a grid (Week 4).

BFS explores the grid level by level. On an unweighted grid it finds the
shortest path in number of steps. This is your first search algorithm and the
foundation for Dijkstra and A*.
"""

from __future__ import annotations

from collections import deque

from src.grid.grid import neighbors

def reconstruct_path(came_from, goal):
    """Reconstructs the path in a shortest path algorithm, given a came_from array describing the previous node in the path for each node.

    Returns a list of cells [start, ..., goal].
    """
    if (goal not in came_from):
        return None
    path = []
    while goal != None:
        path.append(goal)
        goal = came_from[goal]
    return path[::-1]

def bfs(grid, start, goal, connectivity=4):
    """Finds a shortest path from start to goal using BFS.

    Returns a list of cells [start, ..., goal], or None if no path exists.
    """
    frontier = deque([start])
    came_from = dict()
    came_from[start] = None
    while (len(frontier) > 0) and (goal not in came_from):
        currentCell = frontier.popleft()
        for neighborCell in neighbors(grid, currentCell, connectivity):
            if (neighborCell in came_from):
                continue
            came_from[neighborCell] = currentCell
            frontier.append(neighborCell)
    return reconstruct_path(came_from, goal)

def bfs_benchmark(grid, start, goal, connectivity=4):
    """Finds a shortest path from start to goal using BFS.

    Returns a list of cells [start, ..., goal], along with the number of nodes expanded.
    """
    frontier = deque([start])
    came_from = dict()
    came_from[start] = None
    nodes_expanded = 0
    while (len(frontier) > 0) and (goal not in came_from):
        currentCell = frontier.popleft()
        nodes_expanded += 1
        for neighborCell in neighbors(grid, currentCell, connectivity):
            if (neighborCell in came_from):
                continue
            came_from[neighborCell] = currentCell
            frontier.append(neighborCell)
    return (reconstruct_path(came_from, goal), nodes_expanded)
