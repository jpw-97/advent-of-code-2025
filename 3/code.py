from itertools import combinations

# part 1
    # systematically find largest l->r 2-digit combination of values


answer_1 = 0
answer_2 = 0

with open('resources/input.txt') as f:
    
    for line in f:
        line = line.strip()
        
        max_value = 0
        for i in range(len(line)):
            for j in range(i + 1, len(line)):
                two_digit = int(line[i] + line[j])
                max_value = max(max_value, two_digit)
        
        answer_1 += max_value

    # question 2; as above but for 12 digits
        # takes a while to run... generate all possible 12-digit positions for each line
        # compare maximums at each combination, as combinations cycle l-r
    # max_12_value = 0

    # for positions in combinations(range(len(line)), 12):
    #     twelve_digit = ''.join(line[pos] for pos in positions)
    #     max_12_value = max(max_12_value, int(twelve_digit))

    # answer_2 += max_12_value

    # print(answer_2)

    # option 2: create a 12-digit 'stack', walk left to right. 
    # if the current digit is bigger than the last chosen digit, pop the smaller one
    
        if len(line) >= 12:
            removal = len(line) - 12
            stack = []

            for ch in line:
                while stack and removal > 0 and stack[-1] < ch:
                    stack.pop() # remove last element of list
                    removal -= 1
                stack.append(ch)

            # above won't reduce each line to 12 digits, but it will shunt 'best 12' to left, so slice for first 12
            best_12 = ''.join(stack[:12])
            print(best_12)
            max_12_value = int(best_12)
        else:
            max_12_value = 0

        answer_2 += max_12_value

    print(answer_1)
    print(answer_2)