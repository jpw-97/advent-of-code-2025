import pandas as pd

df = pd.read_csv("resources/input.txt", header=None)
df = df.T

answer_1 = 0
answer_2 = 0

for _, row in df.iterrows():
    value = row[0]
    start, end = map(int, value.split("-"))
    
    while start <= end:

        if len(str(start)) % 2 == 0:
            slice_start_index = int((len(str(start)) / 2))
            start_str = str(start)

            first_seq = int(start_str[:slice_start_index])
            second_seq = int(start_str[slice_start_index:])

            if first_seq == second_seq:
                invalid_id = start
                answer_1 += invalid_id

        start += 1
    
print(answer_1) # part 1 answer

# part 2

for _, row in df.iterrows():
    value = row[0]
    start, end = map(int, value.split("-"))

    for i in range(start, end + 1):
        num = str(i)
        if len(num) > 1:
            largest_repeat = len(num) // 2 # largest repeat has to be half the length of number

            for j in range(largest_repeat, 0, -1):
                digits = [num[k:k+j] for k in range(0, len(num), j)]
                if len(set(digits)) == 1: # set removes duplicates so if len == 1 then match has been found
                    answer_2 += i
                    break # avoid overcounting

print(answer_2)
