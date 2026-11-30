"""Week 7: benchmark the planners against each other.

Runs each planner on each map and prints a comparison table.

TODO (Week 7):
  - load each map in maps/
  - run bfs, dijkstra, astar on it; time each with time.perf_counter()
  - print a table: planner | map | path length | nodes expanded | seconds
"""

import time  # noqa: F401
import os
from src.grid.grid import load_map
from src.planners.bfs import bfs_benchmark
from src.planners.dijkstra import dijkstra_benchmark
from src.planners.astar import astar


def main():
    print(f"| {'planner':^10} | {'map':^12} | {'path length':^11} | {'nodes expanded':^14} | {'seconds':^9} |")
    for file_name in os.listdir('maps'):
        drone_map = load_map('maps/'+file_name)
        bfs_start = time.perf_counter()
        bfs_path, bfs_nodes_expanded = bfs_benchmark(drone_map, (0,0), (drone_map.shape[0]-1,drone_map.shape[1]-1), connectivity=4)
        bfs_time = round(time.perf_counter() - bfs_start, 7)
        print(f"| {'bfs':^10} | {file_name:^12} | {len(bfs_path):^11} | {bfs_nodes_expanded:^14} | {bfs_time:^9} |")

        dijkstra_start = time.perf_counter()
        dijkstra_path, dijkstra_nodes_expanded = dijkstra_benchmark(drone_map, (0,0), (drone_map.shape[0]-1,drone_map.shape[1]-1), connectivity=4)
        dijkstra_time = round(time.perf_counter() - dijkstra_start, 7)
        print(f"| {'dijkstra':^10} | {file_name:^12} | {len(dijkstra_path):^11} | {dijkstra_nodes_expanded:^14} | {dijkstra_time:^9} |")

        astar_start = time.perf_counter()
        astar_path, astar_nodes_expanded = astar(drone_map, (0,0), (drone_map.shape[0]-1,drone_map.shape[1]-1), connectivity=4)
        astar_time = round(time.perf_counter() - astar_start, 7)
        print(f"| {'astar':^10} | {file_name:^12} | {len(astar_path):^11} | {astar_nodes_expanded:^14} | {astar_time:^9} |")


if __name__ == "__main__":
    main()

