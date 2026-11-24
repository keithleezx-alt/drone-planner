# ROS Simulation Sprint — A\* Exploration in Gazebo

**Dates:** Mon 7 Dec → Wed 30 Dec 2026, in office, no hardware
**Branch:** `ROS-Simulation`

## Sprint goal

By Wednesday 30 Dec, a simulated drone explores an unknown Gazebo world on its
own, using A\* as its global planner, until it has mapped at least 95% of the
reachable area.

The drone explores at a fixed height (1.5 m) with a 2D lidar, so the map is a
flat occupancy grid and the sprint's 2D A\* carries over almost unchanged. Full
3D exploration is a stretch goal.

### Definition of done

- [ ] One launch command starts the simulator, autopilot, bridge, mapper,
      planner, explorer and RViz from a clean terminal
- [ ] The drone takes off, explores and returns to its start point with no
      human input
- [ ] Explores at least 95% of the reachable area in 2 different worlds, each
      within 10 minutes
- [ ] Never comes closer than 0.4 m to an obstacle (logged, not eyeballed)
- [ ] Results from at least 3 runs per world are in a table, with a
      coverage-over-time plot
- [ ] Code reviewed and merged; live demo to the team on Wed 30 Dec

## At a glance

The sprint has 17 working days, accounting that the office is closed on Fri 25 Dec.
The weeks before and after Christmas are short, so the rooms test world moves
into week 1 and the mapper into week 2.

| Week | Dates | Theme | Gate |
|---|---|---|---|
| 1 | Mon 7 – Fri 11 Dec | Install the environment | Fri 11 Dec: drone appears in Gazebo, its topics show in ROS 2 |
| 2 | Mon 14 – Fri 18 Dec | Run the sim, fly from ROS 2, start mapping | Fri 18 Dec: 5 m square flown from code, `/map` fills in as it flies |
| 3 | Mon 21 – Thu 24 Dec | A\* global planner on the live map | Thu 24 Dec: 3 goals reached, planning under 0.5 s |
| 4 | Mon 28 – Wed 30 Dec | Explore the environment with A\* | Wed 30 Dec: 95% of area mapped, drone returns home, team demo |

The mentor signs off each gate before the next week starts.

### How the parts connect

```
 Gazebo + PX4  --scan + pose-->  Mapper  --/map-->  Explorer
 (sim drone,                     (lidar to          (picks the best
  lidar)                          occupancy grid)    frontier)
      ^                              |                   |
  setpoints                        /map                 goal
      |                              v                   |
  Follower  <------/plan------  A* global planner  <-----+
  (flies the path)              (safe path to the goal)
```

The loop repeats until the explorer finds no frontiers left. Weeks 1–2 build
the simulator side and the mapper; week 3 adds the planner and follower; week
4 adds the explorer.

## Week 1 (7–11 Dec): Install the environment

**Goal:** ROS 2 Jazzy, Gazebo Harmonic and PX4 are installed on Ubuntu 24.04,
and a simulated drone appears in Gazebo. Budget 2 days for installing; it's
where sim projects lose the most time.

**1. ROS 2 Jazzy** ([official guide](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html);
check it first, the repository setup step changes occasionally)

```bash
sudo apt update && sudo apt install -y software-properties-common curl
sudo add-apt-repository universe
export ROS_APT_SOURCE_VERSION=$(curl -s https://api.github.com/repos/ros-infrastructure/ros-apt-source/releases/latest | grep -F "tag_name" | awk -F\" '{print $4}')
curl -L -o /tmp/ros2-apt-source.deb "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${ROS_APT_SOURCE_VERSION}/ros2-apt-source_${ROS_APT_SOURCE_VERSION}.$(. /etc/os-release && echo $VERSION_CODENAME)_all.deb"
sudo dpkg -i /tmp/ros2-apt-source.deb
sudo apt update && sudo apt install -y ros-jazzy-desktop ros-dev-tools
echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc
```

Check: in two terminals, run `ros2 run demo_nodes_cpp talker` and
`ros2 run demo_nodes_py listener`. Messages should flow.

**2. Gazebo Harmonic + ROS bridge**

```bash
sudo apt install -y ros-jazzy-ros-gz
```

Check: `gz sim shapes.sdf` opens a world with shapes.

**3. PX4 autopilot (simulated)** ([PX4 Gazebo guide](https://docs.px4.io/main/en/sim_gazebo_gz/))

```bash
git clone https://github.com/PX4/PX4-Autopilot.git --recursive ~/PX4-Autopilot
bash ~/PX4-Autopilot/Tools/setup/ubuntu.sh
# log out and back in, then:
cd ~/PX4-Autopilot && make px4_sitl gz_x500
```

Check: Gazebo opens with a quadrotor; typing `commander takeoff` in the PX4
shell lifts it.

**4. ROS 2 ↔ PX4 bridge + tools** ([PX4 ROS 2 guide](https://docs.px4.io/main/en/ros2/user_guide.html))

- Build the Micro XRCE-DDS Agent as the PX4 guide describes, then run
  `MicroXRCEAgent udp4 -p 8888`
- Create a workspace `~/ros2_ws/src` and clone `px4_msgs` into it; `colcon build`
- Install QGroundControl (the ground station app)

Check: with PX4 and the agent running, `ros2 topic list | grep fmu` shows the
drone's topics.

**5. Build the rooms test world:** rooms joined by doorways, about
20 m × 20 m, as an SDF file in `Tools/simulation/gz/worlds`.

**Gate (Fri 11 Dec):** All four checks pass on the sim station, the rooms world
loads, and the install steps that differed from this page are written down.

## Week 2 (14–18 Dec): Run the sim, fly from ROS 2, start mapping

**Goal:** A drone with a 2D lidar flies in a walled Gazebo world, its lidar
scans and position show up in ROS 2, a ROS 2 node flies it through waypoints,
and an occupancy map builds as it flies.

**Start the sim with a lidar drone in a world with walls**

```bash
cd ~/PX4-Autopilot && PX4_GZ_WORLD=walls make px4_sitl gz_x500_lidar_2d
```

If that model or world isn't in your PX4 version, check the list on PX4's
[Gazebo vehicles page](https://docs.px4.io/main/en/sim_gazebo_gz/vehicles.html)
and its worlds folder (`Tools/simulation/gz/worlds`).

**Bring the lidar into ROS 2**

```bash
gz topic -l | grep scan   # find the lidar's Gazebo topic name
ros2 run ros_gz_bridge parameter_bridge <that_topic>@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan --ros-args -r <that_topic>:=/scan
```

Check: RViz2 shows the `/scan` points tracing the walls.

**Tasks**

- [ ] Fly once by hand with QGroundControl to see normal behaviour
- [ ] Write a tested helper for coordinate conventions: ROS uses
      east-north-up, PX4 uses north-east-down
- [ ] Write a node that streams position targets, switches PX4 to computer
      (offboard) control, arms, flies a 5 m square at 1.5 m height, and lands
- [ ] Publish the drone's pose as a ROS transform so RViz can place the lidar
      scan in the world
- [ ] **Mapper node:** keep a grid at 0.1 m per cell with three states:
      unknown, free, occupied. For each lidar beam, mark cells along the beam
      as free and the cell it hits as occupied. Publish it as `/map`
      (`nav_msgs/OccupancyGrid`)
- [ ] One launch file starts the agent, bridge, nodes and RViz

**Gate (Fri 18 Dec):** The square is flown live from your node, with the scan
lined up against the walls and `/map` filling in as it flies.

## Week 3 (21–24 Dec): A\* global planner on the live map

**Goal:** An A\* global planner sends the drone to any goal clicked in RViz,
around walls it has seen. Four working days: assume 24 Dec ends early.

**Tasks**

- [ ] **Planner node:** on a goal from RViz's "2D Goal Pose", grow obstacles
      by the drone radius plus margin (0.4 m), run the sprint's 8-connected
      A\*, smooth the path with line-of-sight checks, publish `/plan`
      (`nav_msgs/Path`)
- [ ] Decide how A\* treats unknown cells: as free (optimistic, faster) or as
      blocked (safe, can get stuck). Try both and note the difference
- [ ] **Follower node:** fly the path waypoint by waypoint using week 2's
      offboard code
- [ ] Replan when a new obstacle appears on the remaining path
- [ ] Log planning time, path length and closest distance to an obstacle for
      every goal
- [ ] **Explorer, part 1:** find frontier cells in `/map` (free cells next to
      unknown ones), group neighbouring ones into clusters, and drop clusters
      smaller than 0.5 m. Show them in RViz

**Gate (Thu 24 Dec):** The drone reaches 3 goals picked by someone in the
room, in the rooms world, without touching a wall. Planning takes under 0.5 s
per goal.

## Week 4 (28–30 Dec): Explore the environment with A\*

**Goal:** The drone explores an unknown world on its own. The explorer keeps
picking the next place to look, A\* plans the route there, and the loop repeats
until nothing is left to discover.

The method is frontier exploration (Yamauchi, 1997). A frontier is a free cell
next to an unknown cell: the edge of what the drone knows. Flying to frontiers
pushes that edge out until none are left.

**Tasks**

- [ ] Score each frontier cluster by A\* path length from the drone (closer is
      better) and its size (bigger reveals more); send the best as the
      planner's goal
- [ ] Pick a new frontier when the current one is reached, becomes known, or
      can't be reached; blacklist those that fail twice
- [ ] Finish when no frontier clusters remain: fly back to the start and land
- [ ] Safety: hover if the map or pose stops updating for over 0.5 s, or no
      path is found
- [ ] Run 3 explorations in each of the 2 worlds; record coverage over time,
      time to 95%, distance flown and closest approach to a wall

**In the room:** Tuesday 29 Dec is a full rehearsal with the mentor trying to
break it. Features freeze at 18:00 Tuesday.

**Demo, Wed 30 Dec 15:00 (10 min + questions):** Launch in the rooms world,
then watch the map fill in live in RViz as the drone explores and returns
home. Close with the results table and coverage plot.

**Gate (Wed 30 Dec):** Every item in the definition of done is ticked.

## Backlog

15 tickets add up to 15.5 days of estimated work in 17 working days. Week 4
has no slack, so anything late in week 3 cuts into the demo.

| # | Ticket | Week | Estimate (days) | Status |
|---|---|---|---|---|
| 1 | Install ROS 2 Jazzy and Gazebo Harmonic | 1 | 1 | Not started |
| 2 | Install PX4, the XRCE-DDS agent and px4_msgs | 1 | 1.5 | Not started |
| 3 | Pass all four install checks; write down what differed | 1 | 0.5 | Not started |
| 4 | Build the rooms test world | 1 | 1 | Not started |
| 5 | Lidar drone in the walls world, scan bridged to `/scan` | 2 | 1 | Not started |
| 6 | Coordinate conversion helper with tests | 2 | 0.5 | Not started |
| 7 | Offboard node flies the 5 m square | 2 | 1.5 | Not started |
| 8 | Occupancy mapper node publishing `/map` | 2 | 1.5 | Not started |
| 9 | A\* planner node: obstacle growing, smoothing, `/plan` | 3 | 1.5 | Not started |
| 10 | Path follower with replanning on new obstacles | 3 | 1.5 | Not started |
| 11 | Frontier detection and clustering | 3 | 1 | Not started |
| 12 | Frontier scoring and the exploration loop | 4 | 1 | Not started |
| 13 | Safety holds and return to start | 4 | 0.5 | Not started |
| 14 | 6 exploration runs, results table and coverage plot | 4 | 0.5 | Not started |
| 15 | Rehearsal and team demo | 4 | 1 | Not started |

## Risks and fallbacks

| Risk | Early sign | Fallback |
|---|---|---|
| Install takes more than 2 days | Week 1 Wednesday, a check still fails | Use PX4's prebuilt development container; the mentor pairs on it |
| No GPU, the simulator runs slowly | Gazebo under 10 frames a second | Run Gazebo with no window (`HEADLESS=1`) and watch in RViz |
| PX4 adds too much to debug | Offboard control not working by Wed 16 Dec | Explore with a simple ground robot in Gazebo first; move to the drone once the loop works |
| Map drifts or smears | Walls appear doubled in `/map` | Check transforms and coordinate conventions first; use the simulator's exact pose rather than PX4's estimate |
| Drone gets stuck between frontiers | Same frontier picked over and over | Blacklist failed frontiers; add a minimum distance to the next goal |
| A\* too slow on a big map | Planning over 0.5 s | Coarser grid (0.2 m), or plan on a downsampled copy of the map |
| Holiday absences or week 3 slips | Gate 3 missed on 24 Dec | Demo exploration in the simpler walls world only |
