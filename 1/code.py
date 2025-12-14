import pandas as pd

df = pd.read_csv("resources/input.txt", header=None, names=["value"])
# df = pd.read_csv("resources/input.txt", header=None, names=["value"])
df["direction"] = df["value"].str[0]
df["amount"] = df["value"].str[1:].astype(int)

zeroes = 0
clicks = 0

start = 50

# part 1
for index, row in df.iterrows():
    if row["direction"] == 'R':
        start = (start + row["amount"]) % 100
        if start == 0:
            zeroes += 1
    elif row["direction"] == 'L':
        start = (start - row["amount"]) % 100
        if start == 0:
            zeroes += 1
print(f"Part 1 answer: {zeroes}")

zeroes = 0
# part 2
for index, row in df.iterrows():
    if row["direction"] == 'R':
        i0 = (100 - start) % 100
    else:
        i0 = start % 100

    if i0 == 0:
        i0 = 100

    if row["amount"] >= i0:
        zeroes += 1 + (row["amount"] - i0) // 100

    if row["direction"] == 'R':
        start = (start + row["amount"]) % 100
    else:
        start = (start - row["amount"]) % 100

print(f"Part 2 answer: {zeroes}")