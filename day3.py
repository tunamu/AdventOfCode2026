def day3part1()-> int:
    with open("Datas/day3_data.txt") as f:
        lines = f.readlines()
    # for testing the size of the data
    #print(f"line count: {len(lines)}")
    #print(f"line size: {len(lines[0])}")

    square_sum = 0

    for line_idx in range(len(lines)):
        for element_idx in range(len(lines[line_idx])):
            if lines[line_idx][element_idx] == "#":
                for remain_element_idx in range(element_idx+1, len(lines[line_idx])):
                    if lines[line_idx][remain_element_idx] == "#" and (
                            line_idx + (remain_element_idx - element_idx)) <= len(lines) - 1 and \
                            lines[line_idx + (remain_element_idx - element_idx)][element_idx] == "#" and \
                            lines[line_idx + (remain_element_idx - element_idx)][remain_element_idx] == "#":
                        square_sum += 1

    # TEST CONDITIONS
    # lines[line_idx][element_idx]                              for up left corner          5-7
    # lines[line_idx][remain_element_idx]                       for up right corner         5-9
    # lines[line_idx+remain_element_idx][element_idx]           for bottom left corner      7-7
    # lines[line_idx+remain_element_idx][remain_element_idx]    for bottom right corner     7-9

    return square_sum

def day3part2() -> int:
    with open("Datas/day3_data.txt") as f:
        lines = f.readlines()

    square_sum = 0

    for line_idx in range(len(lines)):
        for element_idx in range(len(lines[line_idx])):
            if lines[line_idx][element_idx] == "#":
                for diff_value in range(2, (len(lines)-line_idx)+(len(lines[line_idx])-element_idx)):
                    for diff_idx in range(1,diff_value):
                        if (line_idx + diff_value - diff_idx) >= 0 and (
                                element_idx + diff_value - (2 * diff_idx)) >= 0 and (element_idx - diff_idx) >= 0 and \
                                (line_idx + diff_idx) < len(lines) and (line_idx + diff_value - diff_idx) < len(lines) and (line_idx + diff_value) < len(lines) and \
                                (element_idx + diff_value - diff_idx) < len(lines[line_idx]) and (element_idx - diff_idx) < len(lines[line_idx]) and (element_idx + diff_value - (2 * diff_idx)) < len(lines[line_idx])and \
                                lines[line_idx + diff_idx][element_idx + diff_value - diff_idx] == "#" and \
                                lines[line_idx + diff_value - diff_idx][element_idx - diff_idx] == "#" and \
                                lines[line_idx + diff_value][element_idx + diff_value - (2 * diff_idx)] == "#":
                            square_sum += 1

    return square_sum


if __name__ == '__main__':
    part1_result = day3part1()
    part2_result = day3part2()

    print(f"Part 1: Square_count {part1_result}")
    print(f"Part 2: Total squares {part1_result + part2_result}")