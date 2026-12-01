Write docs/reflection.md: how do these 2D planners relate to planning on the drone's 3D VIO map? What changes (state space, obstacle source, replanning)?Write docs/reflection.md: how do these 2D planners relate to planning on the drone's 3D VIO map? What changes (state space, obstacle source, replanning)?

BFS, dijkstra, astar and rrt help to find the path from start to goal in 2d grid, this is useful foundation to help drone find path. However, 3d navigation has much more complexities than on 2d.

Differences between 2d planners and drone in 3d space:
- State space:
    -When using bfs, dijkstra, astar, each state is occupying discrete grid cells. However, in real life the drone moves through continous space and can lie on the boundaries.
    -2d planners only have x,y while the drone would need to navigate x,y,z, which has more complexities
    -Might need to take into account physical aspects like the drones' velocity or acceleration
    -RRT might be more feasible as it can quickly grow the tree in continuous space. In comparison, bfs, dijkstra, astar is more systematic but not efficient since grid cells grow exponentially as dimensions increase
- Obstacle source/Replanning
    -In 2d planner, map is given and fixed. However, the drone might not have full information at the start and might rely on camera input to find out about surrounding obstacles along the way
    -Planners might need to take into account new information to update viable paths. Previous paths might become unsafe
    -D*lite might be useful for this situation, as it updates new information instead of starting again
