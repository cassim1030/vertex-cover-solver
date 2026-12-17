# Minimum Vertex Cover Solver

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/cassim1030/vertex-cover-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/cassim1030/vertex-cover-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover solver for the make.fun competition
[Minimum Vertex Cover: Fast Exact Graph Kernel](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd).
`main.py` reads a batch of graphs (T up to 64, N up to 40) from
`/input/<id>.in` and writes the minimum vertex cover size of each graph
to `/output/<id>.out`. Method: connected components, Koenig bipartite
matching, bitmask branch-and-bound with leaf reduction and matching lower
bound for sparse graphs, and Tomita MCS coloring maximum independent set
on the complement for dense graphs.
