'''
possible situations
acc = acc + x
acc = acc - x
acc = x - acc
acc = x + acc
acc = acc - x if acc < y
acc = acc - x if acc > y
acc = acc + x if acc < y
acc = acc + x if acc > y
'''

ITEM_NUMBER = 2026

def data_loader()-> list:
    with open("Datas/day11_data.txt") as f:
        line = f.read().splitlines()
    return line

def adder(input:int, value:int, operator:str, reverse:bool)-> int:
    if operator == "+":
        return input + value
    elif operator == "-":
        if reverse:
            return value - input
        return input - value
    else:
        raise Exception(f"Unknown opcode {operator}")

def competitor(input:int, add_value:int, add_operator:str, comp_value:int, comp_operator:str, reverse:bool = False)-> int:
    if comp_operator == ">" and  input > comp_value:
        return adder(input, add_value, add_operator, reverse)
    elif comp_operator == "<" and input < comp_value:
        return adder(input, add_value, add_operator, reverse)
    else:
        return input

def day11part1():
    acc = ITEM_NUMBER
    raw_data = data_loader()

    lines = []
    for element in raw_data:
        lines.append(element.split())

    for line in lines:
        #print(acc, line)
        if len(line) == 5:
            if line[4] == "acc":
                acc = adder(acc, int(line[2]) , line[3], True)
            else:
                acc = adder(acc, int(line[4]) , line[3], False)
        elif len(line) == 9:
            if line[4] == "acc":
                acc = competitor(acc, int(line[2]), line[3], int(line[8]), line[7], True)
            else:
                acc = competitor(acc, int(line[4]) , line[3], int(line[8]), line[7], False)
        else:
            raise Exception(f"Unexpected element in line: {line}")

    print(f"Part 1 result is {acc}")

def reverse_adder(input:int, value:int, operator:str, reverse:bool)-> int:
    if operator == "+":
        if reverse:
            return input - value
        return input - value
    elif operator == "-":
        if reverse:
            return value - input
        return input + value
    else:
        raise Exception(f"Unknown opcode {operator}")

def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    valid = [(a, b) for a, b in intervals if a <= b]
    if not valid:
        return []
    valid.sort(key=lambda x: x[0])
    merged = [valid[0]]
    for start, end in valid[1:]:
        cur_start, cur_end = merged[-1]
        if start <= cur_end + 1:
            merged[-1] = (cur_start, max(cur_end, end))
        else:
            merged.append((start, end))
    return merged

def reverse_adder_interval(low: int, high: int, value: int, operator: str, reverse: bool) -> tuple[int, int]:
    a = reverse_adder(low, value, operator, reverse)
    b = reverse_adder(high, value, operator, reverse)
    return (min(a, b), max(a, b))

def reverse_competitor_interval(
    intervals: list[tuple[int, int]],
    add_value: int,
    add_operator: str,
    comp_value: int,
    comp_operator: str,
    reverse: bool = False,
) -> list[tuple[int, int]]:
    next_intervals: list[tuple[int, int]] = []

    for low, high in intervals:
        if comp_operator == ">":
            # (acc > comp_value)  -> acc <= comp_value
            no_op_high = min(high, comp_value)
            if low <= no_op_high:
                next_intervals.append((low, no_op_high))

            # previous value > comp_value
            cand_low, cand_high = reverse_adder_interval(
                low, high, add_value, add_operator, reverse
            )
            yes_op_low = max(cand_low, comp_value + 1)
            if yes_op_low <= cand_high:
                next_intervals.append((yes_op_low, cand_high))

        elif comp_operator == "<":
            # (acc < comp_value)  -> acc >= comp_value
            no_op_low = max(low, comp_value)
            if no_op_low <= high:
                next_intervals.append((no_op_low, high))

            # previous value < comp_value
            cand_low, cand_high = reverse_adder_interval(
                low, high, add_value, add_operator, reverse
            )
            yes_op_high = min(cand_high, comp_value - 1)
            if cand_low <= yes_op_high:
                next_intervals.append((cand_low, yes_op_high))

        else:
            raise Exception(f"Unknown comparator {comp_operator}")

    return merge_intervals(next_intervals)

def day11part2():
    raw_data = data_loader()
    # Because of the starting on the last command
    raw_data.reverse()

    lines = []
    for element in raw_data:
        lines.append(element.split())

    intervals = [(ITEM_NUMBER, ITEM_NUMBER)]
    for line in lines:
        #print(line)
        if len(line) == 5:
            if line[4] == "acc":
                intervals = merge_intervals([reverse_adder_interval(low, high, int(line[2]), line[3], True) for low, high in intervals])
            else:
                intervals = merge_intervals([reverse_adder_interval(low, high, int(line[4]), line[3], False) for low, high in intervals])
        elif len(line) == 9:
            if line[4] == "acc":
                intervals = reverse_competitor_interval(intervals, int(line[2]), line[3], int(line[8]), line[7], True)
            else:
                intervals = reverse_competitor_interval(intervals, int(line[4]), line[3], int(line[8]), line[7], False)
        else:
            raise Exception(f"Unexpected element in line: {line}")

    #print(f"Number array: {number_list}")
    total_count = sum(high - low + 1 for low, high in intervals)
    print(f"Part 2 result is {total_count}")
    return intervals

if __name__ == '__main__':
    day11part1()
    day11part2()
