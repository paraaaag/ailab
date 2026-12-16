from collections import deque

grid = [[0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 1, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 0, 1, 0]]
start, goal = (0, 0), (4, 4)
actions = {"UP": (-1, 0), "DOWN": (1, 0), "LEFT": (0, -1), "RIGHT": (0, 1)}

def bfs(grid, start, goal):
    queue = deque([start])
    parent = {start: None}
    while queue:
        cur = queue.popleft()
        if cur == goal:
            path = []
            while cur is not None:
                 path.append(cur)
                 cur = parent[cur]
            return path[::-1]
        for name, (dr, dc) in actions.items():
            nr, nc = cur[0] + dr, cur[1] + dc
            if (0 <= nr < 5 and 0 <= nc < 5 and grid[nr][nc] == 0
                     and (nr, nc) not in parent):
                 parent[(nr, nc)] = cur
                 queue.append((nr, nc))
    return None

print("Grid (0 = free, 1 = obstacle):")
for row in grid:
    print(" ", *row)
print("Start =", start, " Goal =", goal, "\n")

path = bfs(grid, start, goal)
if path:
    print("Shortest path found:")
    print(" -> ".join(str(p) for p in path))
    print("Number of steps:", len(path) - 1)
    print("\nPath on grid (R = robot path, # = obstacle):")
    for r in range(5):
         line = ""
         for c in range(5):
             if (r, c) in path:
                 line += "R "
             elif grid[r][c] == 1:
                 line += "# "
             else:
                 line += ". "
         print(" ", line)
else:
    print("No path found")
