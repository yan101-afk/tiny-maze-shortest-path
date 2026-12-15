import os
import re
import sys
path = next(os.scandir('/input')).path
sys.stdout = open(f'/output/{path[7:-3]}.out', 'w')
for grid in re.split(r'\d+ \d+\n', open(path).read())[1:]:
    w = grid.find('\n') + 1
    grid += '\n' * w
    dist = {grid.find('E'): 0}
    queue = list(dist)
    for node in queue:
        for nxt in node + 1, node - 1, node + w, node - w:
            if nxt not in dist and grid[nxt] not in '#\n':
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    print(dist.get(grid.find('S'), -1))
