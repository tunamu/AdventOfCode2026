MICROSECONDS = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}

def data_loader()->list:
    with open('Datas/day9_processed.txt') as f:
        lines = f.read().splitlines()
    return lines

class Stage:
    location = list
    up_neighbor:bool
    right_neighbor:bool
    down_neighbor:bool
    left_neighbor:bool
    open_count: int
    hashtag_count:int
    dot_count:int
    up_dot:bool
    right_dot:bool
    down_dot:bool
    left_dot:bool

    def __init__(self, location:list, up_neighbor:bool, right_neighbor:bool, down_neighbor:bool, left_neighbor:bool, open_count:int, hashtag_count:int, dot_count:int, up_dot:bool, right_dot:bool, down_dot,left_dot:bool):
        self.location = location
        self.up_neighbor = up_neighbor
        self.right_neighbor = right_neighbor
        self.down_neighbor = down_neighbor
        self.left_neighbor = left_neighbor
        self.open_count = open_count
        self.hashtag_count = hashtag_count
        self.dot_count = dot_count
        self.up_dot = up_dot
        self.right_dot = right_dot
        self.down_dot = down_dot
        self.left_dot = left_dot

def data_processor(data:list)-> list:
    if(len(data) == 0) or (len(data) < len(data[0])):
        raise Exception("Invalid data")

    # Whitelist for every neighbor
    up_whitelist = ["|","7","F"]
    right_whitelist = ["-","J","7"]
    down_whitelist = ["|","J","L"]
    left_whitelist = ["-","F","L"]

    stage_list = []
    for i in range(len(data)):
        for j in range(len(data)):

            counter = 0
            hashtag_count = 0
            dot_counter = 0

            up = False
            up_dot = False
            if 0 <= i-1 <= len(data)-1:
                if data[i-1][j] in up_whitelist:
                    up = True
                    counter += 1

                elif data[i-1][j] == ".":
                    up_dot = True
                    dot_counter += 1

                elif data[i - 1][j] == "#":
                    hashtag_count += 1

            else:
                hashtag_count += 1

            down = False
            down_dot = False
            if 0 <= i+1 <= len(data)-1:
                if data[i+1][j] in down_whitelist:
                    down = True
                    counter += 1

                elif data[i+1][j] == ".":
                    down_dot = True
                    dot_counter += 1

                elif data[i + 1][j] == "#":
                    hashtag_count += 1

            else:
                hashtag_count += 1

            left = False
            left_dot = False
            if 0 <= j-1 <= len(data[i])-1:
                if data[i][j-1] in left_whitelist:
                    left = True
                    counter += 1

                elif data[i][j-1] == ".":
                    left_dot = True
                    dot_counter += 1

                elif data[i][j - 1] == "#":
                    hashtag_count += 1

            else:
                hashtag_count += 1

            right = False
            right_dot = False
            if 0 <= j+1 <= len(data[i])-1:
                if data[i][j+1] in right_whitelist:
                    right = True
                    counter += 1

                elif data[i][j+1] == ".":
                    right_dot = True
                    dot_counter += 1

                elif data[i][j+1] == "#":
                    hashtag_count += 1

            else:
                hashtag_count += 1

            stage_list.append(Stage((i,j), up, right, down, left, counter, hashtag_count, dot_counter, up_dot, right_dot, down_dot, left_dot))

    return stage_list

def data_inserter(raw_data:list, data:list)-> list:
    result_data = [list(row) for row in raw_data]

    while True:
        temp_result = [row[:] for row in result_data]
        for i in range(len(result_data)):
            for j in range(len(result_data)):
                point_stage = data[i * len(result_data) + j]
                if result_data[i][j] == "." and point_stage.open_count == 2:
                    if point_stage.up_neighbor and point_stage.right_neighbor:
                        temp_result[i][j] = "L"
                    elif point_stage.up_neighbor and point_stage.left_neighbor:
                        temp_result[i][j] = "J"
                    elif point_stage.down_neighbor and point_stage.right_neighbor:
                        temp_result[i][j] = "F"
                    elif point_stage.down_neighbor and point_stage.left_neighbor:
                        temp_result[i][j] = "7"
                    elif point_stage.up_neighbor and point_stage.down_neighbor:
                        temp_result[i][j] = "|"
                    elif point_stage.left_neighbor and point_stage.right_neighbor:
                        temp_result[i][j] = "-"
                elif result_data[i][j] == "." and point_stage.open_count == 1 and point_stage.open_count + point_stage.dot_count == 2:
                    if (point_stage.up_neighbor and point_stage.right_dot) or (point_stage.up_dot and point_stage.right_neighbor):
                        temp_result[i][j] = "L"
                    elif (point_stage.up_neighbor and point_stage.left_dot) or (point_stage.up_dot and point_stage.left_neighbor):
                        temp_result[i][j] = "J"
                    elif (point_stage.down_neighbor and point_stage.right_dot) or (point_stage.down_dot and point_stage.right_neighbor):
                        temp_result[i][j] = "F"
                    elif (point_stage.down_neighbor and point_stage.left_dot) or (point_stage.down_dot and point_stage.left_neighbor):
                        temp_result[i][j] = "7"
                    elif (point_stage.up_neighbor and point_stage.down_dot) or (point_stage.up_dot and point_stage.down_neighbor):
                        temp_result[i][j] = "|"
                    elif (point_stage.left_neighbor and point_stage.right_dot) or (point_stage.left_dot and point_stage.right_neighbor):
                        temp_result[i][j] = "-"
                elif result_data[i][j] == "." and ((point_stage.hashtag_count == 2 and point_stage.dot_count == 2) or (point_stage.hashtag_count == 1 and point_stage.dot_count == 2 and point_stage.open_count ==0) or (point_stage.hashtag_count == 0 and point_stage.dot_count == 2 and point_stage.open_count ==0)):
                    if point_stage.up_dot and point_stage.right_dot:
                        temp_result[i][j] = "L"
                    elif point_stage.up_dot and point_stage.left_dot:
                        temp_result[i][j] = "J"
                    elif point_stage.down_dot and point_stage.right_dot:
                        temp_result[i][j] = "F"
                    elif point_stage.down_dot and point_stage.left_dot:
                        temp_result[i][j] = "7"
                    elif point_stage.up_dot and point_stage.down_dot:
                        temp_result[i][j] = "|"
                    elif point_stage.left_dot and point_stage.right_dot:
                        temp_result[i][j] = "-"

        if temp_result == result_data:
            break
        else:
            result_data = [row[:] for row in temp_result]
            data = data_processor(result_data)

    return result_data

def data_inserter_with_possibilities(raw_data:list, data:list)-> list:
    result_data = [list(row) for row in raw_data]

    while True:
        temp_result = [row[:] for row in result_data]
        for i in range(len(result_data)):
            for j in range(len(result_data)):
                point_stage = data[i * len(result_data) + j]
                if result_data[i][j] == "." and point_stage.open_count == 2:
                    if point_stage.up_neighbor and point_stage.right_neighbor:
                        temp_result[i][j] = "L"
                    elif point_stage.up_neighbor and point_stage.left_neighbor:
                        temp_result[i][j] = "J"
                    elif point_stage.down_neighbor and point_stage.right_neighbor:
                        temp_result[i][j] = "F"
                    elif point_stage.down_neighbor and point_stage.left_neighbor:
                        temp_result[i][j] = "7"
                    elif point_stage.up_neighbor and point_stage.down_neighbor:
                        temp_result[i][j] = "|"
                    elif point_stage.left_neighbor and point_stage.right_neighbor:
                        temp_result[i][j] = "-"
                elif result_data[i][j] == "." and point_stage.open_count == 1 and ((point_stage.open_count + point_stage.dot_count == 2)or (point_stage.dot_count == 2)):
                    if (point_stage.up_neighbor and point_stage.right_dot) or (point_stage.up_dot and point_stage.right_neighbor):
                        temp_result[i][j] = "L"
                    elif (point_stage.up_neighbor and point_stage.left_dot) or (point_stage.up_dot and point_stage.left_neighbor):
                        temp_result[i][j] = "J"
                    elif (point_stage.down_neighbor and point_stage.right_dot) or (point_stage.down_dot and point_stage.right_neighbor):
                        temp_result[i][j] = "F"
                    elif (point_stage.down_neighbor and point_stage.left_dot) or (point_stage.down_dot and point_stage.left_neighbor):
                        temp_result[i][j] = "7"
                    elif (point_stage.up_neighbor and point_stage.down_dot) or (point_stage.up_dot and point_stage.down_neighbor):
                        temp_result[i][j] = "|"
                    elif (point_stage.left_neighbor and point_stage.right_dot) or (point_stage.left_dot and point_stage.right_neighbor):
                        temp_result[i][j] = "-"
                elif result_data[i][j] == "." and ((point_stage.hashtag_count == 2 and point_stage.dot_count == 2) or (point_stage.hashtag_count == 1 and point_stage.dot_count == 2 and point_stage.open_count ==0) or (point_stage.hashtag_count == 0 and point_stage.dot_count == 2 and point_stage.open_count ==0)):
                    if point_stage.up_dot and point_stage.right_dot:
                        temp_result[i][j] = "L"
                    elif point_stage.up_dot and point_stage.left_dot:
                        temp_result[i][j] = "J"
                    elif point_stage.down_dot and point_stage.right_dot:
                        temp_result[i][j] = "F"
                    elif point_stage.down_dot and point_stage.left_dot:
                        temp_result[i][j] = "7"
                    elif point_stage.up_dot and point_stage.down_dot:
                        temp_result[i][j] = "|"
                    elif point_stage.left_dot and point_stage.right_dot:
                        temp_result[i][j] = "-"

                data = data_processor(temp_result)

        if temp_result == result_data:
            break

        else:
            result_data = [row[:] for row in temp_result]
            data = data_processor(result_data)

    return result_data

def data_tracer(data)-> int:
    total_microseconds = 0

    for x in range(len(data)):
        for y in range(len(data[x])):
            if data[x][y] != "." and data[x][y] != "#":
                second = MICROSECONDS[data[x][y]]
                location_factor = (1000*y)+x+1
                total_microseconds += second*location_factor

    return total_microseconds

def day9part1():
    raw_data = data_loader()
    data = data_processor(raw_data)
    result_data = data_inserter(raw_data, data)
    traces_value = data_tracer(result_data)
    print(traces_value)

    # the result of part 1 is saved in Datas/day9_processed.txt

def day9part2():
    raw_data = data_loader()
    data = data_processor(raw_data)

    # data_inserter but this time accept all open_value's
    inserted_data = data_inserter(raw_data, data)
    result_data = data_inserter_with_possibilities(inserted_data, data)

    dot_counter = 0
    for line in result_data:
        dot_counter += line.count(".")
        print(line)
    print(dot_counter)

    traces_value = data_tracer(result_data)
    print(traces_value)

    # the result of part 2 is saved in Datas/day9_result.txt

if __name__ == "__main__":
    day9part1()
    day9part2()