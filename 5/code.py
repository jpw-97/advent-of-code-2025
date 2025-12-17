answer_1 = 0

with open("resources/input.txt", "r") as f:
    text = f.read().strip()

    first_section, second_section = text.split("\n\n", 1)

    ranges_minmax = [tuple(map(int, line.split("-"))) for line in first_section.splitlines()]
    numbers = [int(line.strip()) for line in second_section.splitlines()]

    for n in numbers:
        for min_r, max_r in ranges_minmax:
            if min_r <= n <= max_r:
                answer_1 += 1
                break

    print(answer_1)

    ranges = sorted(
        tuple(map(int, line.split("-")))
        for line in first_section.splitlines()
    )

    merged = []
    current_start, current_end = ranges[0]

    for start, end in ranges[1:]:
        if start <= current_end + 1:
            current_end = max(current_end, end)
        else:
            merged.append((current_start, current_end))
            current_start, current_end = start, end
    
    merged.append((current_start, current_end))

    answer_2 = sum(end - start + 1 for start, end in merged)
    print(answer_2)
