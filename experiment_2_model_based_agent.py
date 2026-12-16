GRID = [
    ['S', '.', '.', '.', '.'],
    ['.', '#', '#', '#', '.'],
    ['.', '.', '.', '.', '.'],
    ['.', '#', '.', '#', '.'],
    ['.', '.', '.', '.', 'G'],
]
ROWS, COLS = 5, 5
START, GOAL = (0, 0), (4, 4)
MOVES = {"Up": (-1, 0), "Down": (1, 0), "Left": (0, -1), "Right": (0, 1)}

def manhattan(p):
    return abs(p[0] - GOAL[0]) + abs(p[1] - GOAL[1])

class ModelBasedAgent:
    def __init__(self):
        self.position = START
        self.visited = {START}
        self.known_obstacles = set()
        self.trail = [START]

    def perceive(self):
        r, c = self.position
        for dr, dc in MOVES.values():
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS and GRID[nr][nc] == '#':
                self.known_obstacles.add((nr, nc))

    def choose_move(self):
        r, c = self.position
        options = []
        for name, (dr, dc) in MOVES.items():
            n = (r + dr, c + dc)
            if (0 <= n[0] < ROWS and 0 <= n[1] < COLS
                     and n not in self.known_obstacles and n not in self.visited):
                options.append((manhattan(n), name, n))
        if options:
            options.sort()
            return options[0][1], options[0][2], False
        self.trail.pop()
        prev = self.trail[-1]
        diff = (prev[0] - r, prev[1] - c)
        name = [k for k, v in MOVES.items() if v == diff][0]
        return name, prev, True

    def step(self):
        self.perceive()
        name, new_pos, back = self.choose_move()
        if not back:
            self.trail.append(new_pos)
            self.visited.add(new_pos)
        self.position = new_pos
        return name, back

agent = ModelBasedAgent()
print("%-5s %-9s %-7s %-10s %-4s" % ("Step", "Position", "Action", "Obstacles", "h(n)"))
print("-" * 45)
step = 0
while agent.position != GOAL:
    step += 1
    action, back = agent.step()
    note = " (backtrack)" if back else ""
    print("%-5d %-9s %-7s %-10d %-4d%s" % (step, str(agent.position), action,
          len(agent.known_obstacles), manhattan(agent.position), note))

print("-" * 45)
print("Goal reached in", step, "steps")
print("Final path from memory:", agent.trail)
print("Known obstacles       :", sorted(agent.known_obstacles))

for (r, c) in agent.trail[1:-1]:
    GRID[r][c] = '*'
print("\nGrid with path (*):")
for row in GRID:
    print(" " + " ".join(row))
