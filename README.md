# Drone Planner Sprint — Intern Workspace
start is top left, goal is bottom right

connectivity 4: each planner run once on each map
bfs           simple.txt    14               46               0.000207
dijkstra      simple.txt    14               46               0.000261
astar         simple.txt    14               40               0.000155
bfs           maze.txt      18               24               0.000064
dijkstra      maze.txt      18               26               0.000135
astar         maze.txt      18               20               0.000072
bfs           open.txt      10               32               0.000110
dijkstra      open.txt      10               32               0.000099
astar         open.txt      10               32               0.000121

connectivity 4: each planner run 100 times on each map and obtain average
planner       map           path length      nodes expanded   time
----------------------------------------------------------------------------------------------------
bfs           simple.txt    14               46               0.000095
dijkstra      simple.txt    14               46               0.000110
astar         simple.txt    14               40               0.000095
bfs           maze.txt      18               24               0.000034
dijkstra      maze.txt      18               26               0.000046
astar         maze.txt      18               20               0.000047
bfs           open.txt      10               32               0.000048
dijkstra      open.txt      10               32               0.000059
astar         open.txt      10               32               0.000091

connectivity 8: each planner run once on each map
planner       map           path length      nodes expanded   time
----------------------------------------------------------------------------------------------------
bfs           simple.txt    9                45               0.000196
dijkstra      simple.txt    9                46               0.000184
astar         simple.txt    9                16               0.000132
bfs           maze.txt      16               28               0.000100
dijkstra      maze.txt      16               31               0.000124
astar         maze.txt      16               18               0.000086
bfs           open.txt      7                32               0.000196
dijkstra      open.txt      7                32               0.000135
astar         open.txt      7                17               0.000102

connectivity 8: each planner run 100 times on each map and obtain average
planner       map           path length      nodes expanded   time
----------------------------------------------------------------------------------------------------
bfs           simple.txt    9                45               0.000122
dijkstra      simple.txt    9                46               0.000147
astar         simple.txt    9                16               0.000074
bfs           maze.txt      16               28               0.000066
dijkstra      maze.txt      16               31               0.000103
astar         maze.txt      16               18               0.000059
bfs           open.txt      7                32               0.000093
dijkstra      open.txt      7                32               0.000101
astar         open.txt      7                17               0.000078

conclusion:
For connectivity 4:
-bfs is most efficient as shorter runtime
-astar expanded less nodes, but this did not translate into faster execution
-could be because bfs has little calculation, while astar has additional heuristic calculation
For connectivity 8:
-astar is most efficient, not only does it achieve shortest runtime, it expands less nodes
-path length decreased when diagonal movement allowed

-dijkstra did not consistently outperform bfs, could be because movement costs does not differ much, dq added overheads

jingyi has been here :)
Welcome. Over 7 weeks you'll build a 2D path planner from scratch — command line
and git first, then BFS, Dijkstra, A\*, and RRT. This repo is **your workspace**:
it ships with folders, stub files, and tests. Your job is to fill in the stubs
until the tests pass, one week at a time.

There is a separate **reference repo** (your mentor has the link). Try each week
yourself *before* looking at it.

---

## How this works — read this once, fully

Every week follows the same loop. This loop *is* the point — by week 3 it should
be automatic.

1. **Start the week on a fresh branch**
   ```bash
   git checkout main
   git pull
   git checkout -b week-3-grid
   ```
2. **Do the week's tasks** (see `docs/week-XX.md`). Commit as you go — small,
   meaningful commits, not one giant commit at the end.
   ```bash
   git add src/grid/grid.py
   git commit -m "Add 8-connected neighbor lookup"
   ```
3. **Run the tests for that week** until they pass:
   ```bash
   pytest tests/test_week3.py -v
   ```
4. **Push and open a Pull Request** into `main`. Fill in the PR checklist.
   ```bash
   git push -u origin week-3-grid
   ```
   Then open the PR on GitHub.
5. **Your mentor reviews the PR.** Address comments by pushing more commits to the
   same branch. When approved, **you merge it**.
6. Next week, branch off the updated `main` again.

> The PR is the deliverable each week. "It works on my machine" doesn't count
> until it's a merged PR with green tests.

---

## One-time setup (Week 1)

```bash
# clone your copy
git clone <your-repo-url>
cd drone-planner-sprint

# make a virtual environment and activate it
python3 -m venv .venv
source .venv/bin/activate

# install dependencies
pip install -r requirements.txt

# confirm everything runs
pytest -v
```

At the start you'll see most tests **fail** — that's expected. They turn green as
you implement each week.

---

## Repo layout

```
src/
  grid/        grid map representation + helpers  (Week 3)
  planners/    bfs, dijkstra, astar, rrt          (Weeks 4-6)
tests/         one test file per week — your target
maps/          sample maps to plan across
benchmarks/    compare planners (Week 7)
docs/          the week-by-week task briefs
```

## The 7 weeks at a glance

| Week | Branch name          | You deliver                                  |
|------|----------------------|----------------------------------------------|
| 1    | `week-1-setup`       | venv + a hello-world script, run from CLI    |
| 2    | `week-2-git`         | this repo cloned, a practice PR merged       |
| 3    | `week-3-grid`        | grid map + neighbor lookup + visualization   |
| 4    | `week-4-bfs-dijkstra`| working BFS and Dijkstra                     |
| 5    | `week-5-astar`       | working A\* + comparison write-up            |
| 6    | `week-6-rrt`         | RRT (and RRT\* if time)                       |
| 7    | `week-7-benchmark`   | benchmark script + README + short reflection |

Full task briefs and resources are in `docs/`.

## Ground rules

- Ask early. Stuck for 30+ minutes with no progress → ask your mentor.
- Commit messages describe *what changed and why*, not "fix" or "update".
- Never commit your `.venv/` (it's in `.gitignore` already).
- Understand before you copy. If you use the reference repo, retype and explain it.

> Run the benchmark as a module: `python -m benchmarks.compare`
