from collections import deque

N = 3
START = (tuple(range(N, 0, -1)), (), ())
GOAL = ((), (), tuple(range(N, 0, -1)))

def successors(state):
    result = []
    for src in range(3):
        if state[src]:
            disk = state[src][-1]
            for dst in range(3):
                if dst != src and (not state[dst] or state[dst][-1] > disk):
                    pegs = [list(p) for p in state]
                    pegs[src].pop()
                    pegs[dst].append(disk)
                    new_state = tuple(tuple(p) for p in pegs)
                    result.append(((disk, src + 1, dst + 1), new_state))
    return result

def bfs(start, goal):
    queue = deque([start])
    parent = {start: (None, None)}
    explored = 0
    while queue:
        state = queue.popleft()
        explored += 1
        if state == goal:
            path = []
            while parent[state][0] is not None:
                 prev, move = parent[state]
                 path.append((move, state))
                 state = prev
            return path[::-1], explored
        for move, nxt in successors(state):
            if nxt not in parent:
                 parent[nxt] = (state, move)
                 queue.append(nxt)
    return None, explored

solution, explored = bfs(START, GOAL)
print("Initial State:", START)
print("Goal State   :", GOAL)
print()
print("%-5s %-26s %s" % ("Move", "Action", "State after move"))
print("-" * 62)
for i, (move, state) in enumerate(solution, 1):
    print("%-5d Disk %d: Peg %d -> Peg %d     %s" % (i, move[0], move[1], move[2], state))
print("-" * 62)
print("States explored by BFS :", explored)
print("Total moves in solution:", len(solution), " (2^%d - 1 = %d)" % (N, 2 ** N - 1))
