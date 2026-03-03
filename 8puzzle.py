import heapq

GOAL = [[1,2,3],
        [8,0,4],
        [7,6,5]]

DIRS = [(-1,0),(1,0),(0,-1),(0,1)]

def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

def heuristic(state):
    distance = 0
    for i in range(3):
        for j in range(3):
            value = state[i][j]
            if value != 0:
                for x in range(3):
                    for y in range(3):
                        if GOAL[x][y] == value:
                            distance += abs(x - i) + abs(y - j)
    return distance

def to_tuple(state):
    return tuple(tuple(row) for row in state)

def print_state(state):
    for row in state:
        print(row)
    print()

def a_star(start):
    pq = []
    heapq.heappush(pq, (heuristic(start), 0, start, [start]))
    visited = set()

    while pq:
        f, g, state, path = heapq.heappop(pq)

        if state == GOAL:
            print("\nGoal Reached!\n")
            print("Total steps:", g)
            print("\nSolution Path:\n")
            for step in range(len(path)):
                print("Step", step)
                print_state(path[step])
            return

        visited.add(to_tuple(state))
        x, y = find_blank(state)

        for dx, dy in DIRS:
            nx, ny = x + dx, y + dy
            if 0 <= nx < 3 and 0 <= ny < 3:
                new_state = [row[:] for row in state]
                new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]

                if to_tuple(new_state) not in visited:
                    heapq.heappush(
                        pq,
                        (g+1+heuristic(new_state),
                         g+1,
                         new_state,
                         path + [new_state])
                    )

    print("No Solution Found!")

print("Enter numbers for the initial state:")
nums = list(map(int, input().split()))

start_state = [nums[0:3], nums[3:6], nums[6:9]]

print("\nInitial State:")
print_state(start_state)

a_star(start_state)
