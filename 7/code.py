from re import X


with open("resources/input.txt", "r") as f:
    manifold = [line.strip() for line in f]

    rows, cols = len(manifold), len(manifold[0])

    for y in range(rows):
        for x in range(cols):
            if manifold[y][x] == "S":
                start_row, start_col = y, x
                break

    active_beams = {start_col}
    answer_1 = 0

    for y in range(start_row + 1, rows):
        next_beams = set()

        for x in active_beams:
            if x < 0 or x >= cols:
                continue # ignore out of bounds beams

            cell = manifold[y][x]

            if cell == '.':
                next_beams.add(x)

            elif cell == '^':
                answer_1 += 1
                next_beams.add(x - 1)
                next_beams.add(x + 1)
            
            active_beams = next_beams

            if not active_beams:
                break

print(answer_1)




with open("resources/input.txt", "r") as f:
    splits = {}

    manifold = [line.strip() for line in f]

    rows, cols = len(manifold), len(manifold[0])

    def beam_path(y, x):
        if (y == rows - 1):
            return 1 # end of path
        elif ((y, x) in splits):
            return splits[(y, x)]
        elif (manifold[y][x] == "^"):
            answer_2 = 0
            answer_2 += beam_path(y+1, x-1)
            answer_2 += beam_path(y+1, x+1)
            splits[(y, x)] = answer_2
            return answer_2
        return beam_path(y+1, x)
    
    for y in range(rows):
        for x in range(cols):
            if manifold[y][x] == "S":
                answer_2 = beam_path(1, x)
                break

    print(answer_2)