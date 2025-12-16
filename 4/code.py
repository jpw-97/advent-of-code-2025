
# define adjacent 'directions'

directions = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1), (0, 1), # centre is 0, 0
    (1, -1), (1, 0), (1, 1)
]

with open("resources/input.txt") as f:
    grid = [line.strip() for line in f]

    answer_1 = 0

    rows, cols = len(grid), len(grid[0])

# question 1 -- remove @ where point has no more than 3 adjacent neighbours
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "@":
                continue

            neighbours = 0
            for dr, dc in directions:
                nr, nc = r + dr, c + dc # for each x,y look in each direction (for dr,dc in directions)
                if rows > nr >= 0 and cols > nc >= 0: # make sure pos is not out of bounds
                    if grid[nr][nc] == "@":
                        neighbours += 1 # if @ is adjacent, add a neighbour

            if neighbours < 4: # apply rule
                answer_1 += 1

    print(answer_1)

# question 2 -- keep going. sub deleted positions. how many can then be accessed once cycled through all possible generawtions?
    # find a way to incorporate while loop -- evaluate answer? 
    # all rolls identified for removal must be identified first BEFORE removal
    # use an array to store removals
    # convert grid to list for mutability
    
    grid = [list(line) for line in grid] # convert grid to list of lists as grid has already been read to EOF
    rows, cols = len(grid), len(grid[0])

    answer_2 = 0

    while True:
        to_remove = []

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != "@":
                    continue

                neighbours = 0
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if rows > nr >= 0 and cols > nc >= 0: 
                        if grid[nr][nc] == "@":
                            neighbours += 1

                if neighbours < 4:
                    to_remove.append((r, c))
        
        if not to_remove:
            break

        for r, c in to_remove:
            grid[r][c] = "."

        answer_2 += len(to_remove)

    print(answer_2)