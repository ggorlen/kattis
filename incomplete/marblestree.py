r'''
IDEA 1: for each empty node, bfs to find the nearest node with > 1 marble, then move it to the empty node (not sure if implemented, but we want to break ties between neighbors such that we pick the neighbor with the most, i think)

=> TLE

IDEA 2: so maybe if we have, say, the following, then we want to prune
out leaves and move 2 marbles from 5. so maybe we should do a BFS 
outward from each > 1 marble node until all marbles have been distributed.

start with the largest ones 5 (3), otherwise we'll distribute 1 (2) wrongly

=> WRONG ANSWER

                 2 (1)
                   |
                   |
5 (3) -------- 3 (0) -------- 6 (0)
                   |
                   |
                 1 (2)
                /     \
               /       \
           2 (1)       4 (1)
                       / | \
                      /  |  \
                   7 (0) 8 (2) 9 (0)

IDEA 3: we may also need a priority queue, so not only do we start with
5 (3) but we always pick the largest pile to work on with the next step.

=> TLE

...since that doesn't work basically we want to repeatedly find the min
distance between a "> 1" node and a "0" node, and move, but efficiently.
the ideas behind 1 and 3 are correct, just slow.

IDEA 4:

another idea is do a mutual BFS step by step round robin from all empty
squares. so we take a BFS step from an empty square, see if there's a hit,
then move on to the next one in some order, maybe starting with whichever
next step is adjacent to a >1 node that can supply the 0 node. 

more concretely:
- while there are still 0 nodes:
   - loop over all 0 nodes
     - if this 0-node X has a neighbor with > 1, immediately move it to fix X, taking the largest neighbor > 1
   - now ~all (?) nodes that can be solved with a single move are solved, look for nodes that can be solved in 2 moves? or just start doing heapq bfses?

=> Still TLE on the single pass over 0 nodes followed by heap

can we also use the fact that it's a tree somehow? can we identify all 1 nodes and simply mark their disatance, since these are always pass-through, to shrink the graph?
'''

import heapq
from collections import deque

while True:
    n = int(input())

    if n == 0:
        break

    graph = {}
    extra_marbles = []
    zero_marbles = []
    moves = 0

    for _ in range(n):
        v, marbles, children_count, *d = [int(x) for x in input().split()]
        graph[v] = [-marbles, set(d), v]

        if marbles == 0:
            zero_marbles.append(v)
        elif marbles > 1:
            # use negative marble values to allow max heap behavior
            heapq.heappush(extra_marbles, graph[v])

    for k, v in graph.items():
        for c in v[1]:
            graph[c][1].add(k)

    #for k in graph:
    #    v = graph[k]
    #    v[1] = sorted(list(v[1]), key=lambda x: -graph[x][0]])

    #print("_" * 90)
    #for k,v in graph.items():
    #    print(k,v)
    #print(extra_marbles)

    #extra_marbles.sort(key=lambda x: -graph[x]["marbles"])
    #print('nxxxx', extra_marbles)

    for v in zero_marbles:
        q = deque([[v, 0]])
        seen = set()

        while q:
            vv, steps = q.popleft()

            if vv in seen:
                continue

            seen.add(vv)

            # TLE anyway, but forgot to pick the biggest neighbor 
            # here so may be incorrect anyway
            if graph[vv][0] > 1:
                moves += steps
                graph[vv][0] -= 1
                graph[v][0] += 1
                break

    #seen = set()
    while extra_marbles:
    # for each extra marble node, pick the biggest marble stack and
    # bfs out until you can put it somewhere
        v = heapq.heappop(extra_marbles)
        q = deque([[v, 0]])
        seen = set()

        while q:
            vv, steps = q.popleft()

            if vv[2] in seen:
                continue

            seen.add(vv[2])
    
            if vv[0] == 0:
                moves += steps
                graph[vv[2]][0] -= 1
                graph[v[2]][0] += 1

                if graph[v[2]][0] < -1:
                    heapq.heappush(extra_marbles, graph[v[2]])

                #print("  moving from", v[2], "to", vv[2], "in", steps, "steps")
                break
    
            for c in vv[1]:
                q.append((graph[c], steps + 1))

    #print()
    #for k,v in graph.items():
    #    print(k,v)
    print(moves)
