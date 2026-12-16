CAP_X, CAP_Y = 4, 3
GOAL_X = 2

def successors(state):
    x, y = state
    return [
        ((CAP_X, y), "Fill the 4-litre jug"),
        ((x, CAP_Y), "Fill the 3-litre jug"),
        ((0, y), "Empty the 4-litre jug"),
        ((x, 0), "Empty the 3-litre jug"),
        ((x - min(x, CAP_Y - y), y + min(x, CAP_Y - y)), "Pour 4-litre jug into 3-litre jug"),
        ((x + min(y, CAP_X - x), y - min(y, CAP_X - x)), "Pour 3-litre jug into 4-litre jug"),
    ]

def dfs(start):
    stack = [start]
    parent = {start: (None, "Start")}
    while stack:
        state = stack.pop()
        if state[0] == GOAL_X:
            path = []
            while state is not None:
                 prev, action = parent[state]
                 path.append((state, action))
                 state = prev
            return path[::-1]
        for nxt, action in successors(state):
            if nxt not in parent:
                 parent[nxt] = (state, action)
                 stack.append(nxt)
    return None

solution = dfs((0, 0))
print("Initial State: (0, 0)    Goal: (2, y)\n")
print("%-5s %-8s %s" % ("Step", "State", "Operation"))
print("-" * 52)
for i, (state, action) in enumerate(solution):
    print("%-5d %-8s %s" % (i, str(state), action))
print("-" * 52)
print("Goal reached! 4-litre jug = 2 litres")
print("Number of operations:", len(solution) - 1)
