# 64-Maze Blitz: Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/AndryXSad/maze-blitz-64-solver-01/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/AndryXSad/maze-blitz-64-solver-01/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [make.fun bounty "64-Maze Blitz: Fastest Python Solver Wins"](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142): for each maze in a batch, the fewest 4-directional steps from `S` to `E`, or `-1` if unreachable.

## How it works

Bidirectional breadth-first search over a flat grid padded with one ring of
walls, written for speed:

- Both searches expand one whole layer per round, the smaller frontier first
  inside a round. The first round that finds any meeting edge yields the
  shortest path (the minimum candidate over that layer).
- The padded flat grid turns every move into plain index arithmetic
  (`p-1`, `p+1`, `p-W`, `p+W`) with no bounds checks: the wall ring stops
  every step, and rows can never run together.
- Walls are pre-marked as visited with one C-speed `bytes.translate`, so the
  inner loop tests a single byte per neighbour and never touches a dict, a
  set, or a coordinate pair. Distances live in one plain int list, written
  once per cell when it is first claimed.

## File I/O (read the rules)

The program reads the batch from `/input/<id>.in` and writes one answer line
per maze to `/output/<id>.out`. It never reads stdin and never prints
answers: in grading, stdin is closed and stdout is not read, so a program
that only prints would score nothing.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

Python 3.13, standard library only (`os`). No network, no secrets, no
dependencies.

## Local verification

- All 3 public examples pass byte-identical (`ex1-brief`, `ex2-edges`,
  `p1-practice`, ~212,000 cells): practice wall time ~56 ms on this machine
  including interpreter start, far under the 0.75 s cap per test.
- Differential-tested against an independent reference BFS on ~2,800 random
  mazes (open, random walls, dense walls, rooms, serpentine corridors,
  perfect/braided mazes, walled pockets, edge cases): 0 mismatches.
- A 64-maze stress batch of 921,600 cells (3.7x the hidden-test cap of
  250,000) still finishes in ~111 ms wall time.
