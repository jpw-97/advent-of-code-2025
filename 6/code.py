import pandas as pd
import math
import numpy as np

with open("resources/input.txt", "r") as f:
    # rows = [row.strip() for row in f]
    df = pd.read_fwf(f, header=None, dtype=str)
    df_t = df.transpose()
    
    to_sum = []
    to_mult = []

    for idx, row in df_t.iterrows():
        values = [int(row.iloc[i]) for i in range(4)] # operation is either + or *
        operation = row[4].strip()
        
        if operation == "+":
            to_sum.append(sum(values))

        if operation == "*":
            to_mult.append(math.prod(values))

    print(sum(to_sum) + sum(to_mult)) # answer 1

with open("resources/input.txt") as f:
    lines = [line.rstrip('\n') for line in f if line.strip()]
    
    # find max line length to determine number of columns
    max_len = max(len(line) for line in lines)
    
    # extract column values
    columns = []
    for col_idx in range(max_len):
        column = []
        for row_idx in range(len(lines)):
            if col_idx < len(lines[row_idx]):
                column.append(lines[row_idx][col_idx])
            else:
                column.append(' ')
        columns.append(column)
    
    blocks = []
    current_block = []
    
    for col_idx, col in enumerate(columns):
        is_space_col = all(c.strip() == '' for c in col[:5])
        
        if is_space_col:
            if current_block:
                blocks.append(current_block)
                current_block = []
        else:
            current_block.append(col)
    
    # handle last block
    if current_block:
        blocks.append(current_block)
    
    answer_2 = 0
    for block_idx, block in enumerate(blocks):
        
        # find operator column
        operator = None
        operator_col_idx = None
        for i, col in enumerate(block):
            if len(col) > 4 and col[4].strip() in ['+', '*']:
                operator = col[4].strip()
                operator_col_idx = i
                break
        
        if not operator:
            continue
        
        numbers = []
        
        for col in block:
            digits = []
            for row_idx in range(4):  
                if row_idx < len(col):
                    char = col[row_idx]
                    if char.isdigit():
                        digits.append(char)
            
            # each column produces ONE number by reading top-to-bottom
            if digits:
                number_str = ''.join(digits)
                numbers.append(int(number_str))
        
        # Apply operator
        if numbers and operator == '+':
            problem_result = sum(numbers)
        elif numbers and operator == '*':
            problem_result = math.prod(numbers)
        
        answer_2 += problem_result
    
    print(answer_2)
