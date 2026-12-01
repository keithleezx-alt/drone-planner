"""Week 7: benchmark the planners against each other.

Runs each planner on each map and prints a comparison table.

TODO (Week 7):
  - load each map in maps/
  - run bfs, dijkstra, astar on it; time each with time.perf_counter()
  - print a table: planner | map | path length | nodes expanded | seconds
"""

import time  # noqa: F401
from pathlib import Path
from src.grid.grid import load_map
from src.planners.bfs import bfs_benchmark
from src.planners.dijkstra import dijkstra_benchmark
from src.planners.astar import astar_benchmark
import statistics
def main():
    project_root=Path(__file__).resolve().parent.parent #to get maps from project root
    maps_dir=project_root/"maps"
    planners=[("bfs",bfs_benchmark),("dijkstra",dijkstra_benchmark),("astar",astar_benchmark)] #get planners out to benchmark
    print(f"{'planner':<12}  {'map':<12}  {'path length':<15}  {'nodes expanded':<15}  {'time':<12}"  ) #printing table headings
    print ("-"*100)

    for map_file in maps_dir.glob("*.txt"): #try the different planners for each map
        grid=load_map(str(map_file))
        start=(0,0) #put start and goal at top left and bottom right respectively, all maps conveniently have top left and bottom right free
        goal=(grid.shape[0]-1,grid.shape[1]-1)
        for planner_name, planner_func in planners:
            
            times=[]
            

            start_time=time.perf_counter() #get time of starting
            path,nodes_explored=planner_func(grid,start,goal,connectivity=8) #run planner
            end=time.perf_counter() #get time of end
            duration=end-start_time
                
            if path is None:
                path_length="no path"
            else:
                path_length=len(path)-1 #find the path legth

            print (f"{planner_name:<12}  {map_file.name:<12}  {path_length:<15}  {nodes_explored:<15}  {duration:<12.6f}")



if __name__ == "__main__":
    main()
