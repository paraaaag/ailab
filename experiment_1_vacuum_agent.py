def reflex_vacuum_agent(percept):
    location, status = percept
    if status == "Dirty":
        return "Suck"
    elif location == "A":
        return "Right"
    else:
        return "Left"

rooms = {"A": "Dirty", "B": "Dirty"}
location = "A"
steps = 6
moves = 0
cleaned = 0

print("Initial state -> Room A: %s, Room B: %s, Vacuum in Room %s\n"
      % (rooms["A"], rooms["B"], location))
print("%-5s %-9s %-8s %-8s | %-7s %-7s" %
      ("Step", "Location", "Status", "Action", "Room A", "Room B"))
print("-" * 55)

for step in range(1, steps + 1):
    percept = (location, rooms[location])
    action = reflex_vacuum_agent(percept)
    if action == "Suck":
        rooms[location] = "Clean"
        cleaned += 1
    elif action == "Right":
        location = "B"
        moves += 1
    else:
        location = "A"
        moves += 1
    print("%-5d %-9s %-8s %-8s | %-7s %-7s" %
          (step, percept[0], percept[1], action, rooms["A"], rooms["B"]))

print("-" * 55)
print("Rooms cleaned   :", cleaned)
print("Total movements :", moves)
print("Performance     :", cleaned * 10 - moves, "(10 points per room cleaned, -1 per move)")
