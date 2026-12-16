from collections import deque


def data_loader():
    with open("Datas/day10_data.txt") as f:
        return [line.rstrip("\r\n") for line in f if line.rstrip("\r\n")]


def length_finder(data: list, start_coordinate: tuple, previous_coordinates: tuple | None = None, ) -> tuple[
    bool, list]:
    command_list = []
    temp_start_coordinate = tuple(start_coordinate)
    last_prev = previous_coordinates
    while True:
        point = data[temp_start_coordinate[0]][temp_start_coordinate[1]]
        if point == "S":
            return True, command_list

        up = data[temp_start_coordinate[0] - 1][temp_start_coordinate[1]]
        down = data[temp_start_coordinate[0] + 1][temp_start_coordinate[1]]
        left = data[temp_start_coordinate[0]][temp_start_coordinate[1] - 1]
        right = data[temp_start_coordinate[0]][temp_start_coordinate[1] + 1]

        is_up_open = up in (".", "S") and (temp_start_coordinate[0] - 1, temp_start_coordinate[1]) != last_prev
        is_down_open = down in (".", "S") and (temp_start_coordinate[0] + 1, temp_start_coordinate[1]) != last_prev
        is_left_open = left in (".", "S") and (temp_start_coordinate[0], temp_start_coordinate[1] - 1) != last_prev
        is_right_open = right in (".", "S") and (temp_start_coordinate[0], temp_start_coordinate[1] + 1) != last_prev

        if len(command_list) > 0:
            last_command = command_list[-1]
            if last_command == "U":
                is_down_open = False
            elif last_command == "D":
                is_up_open = False
            elif last_command == "L":
                is_right_open = False
            elif last_command == "R":
                is_left_open = False

        open_count = sum([is_up_open, is_down_open, is_left_open, is_right_open])
        if open_count == 0:
            return False, command_list
        if open_count == 1:
            if is_up_open:
                command_list.append("U")
                temp_start_coordinate = (temp_start_coordinate[0] - 1, temp_start_coordinate[1])
            elif is_down_open:
                command_list.append("D")
                temp_start_coordinate = (temp_start_coordinate[0] + 1, temp_start_coordinate[1])
            elif is_left_open:
                command_list.append("L")
                temp_start_coordinate = (temp_start_coordinate[0], temp_start_coordinate[1] - 1)
            elif is_right_open:
                command_list.append("R")
                temp_start_coordinate = (temp_start_coordinate[0], temp_start_coordinate[1] + 1)
        else:
            min_command: list[str] | None = None
            if is_up_open:
                test_start_coordinate = (temp_start_coordinate[0] - 1, temp_start_coordinate[1])
                test_succesful, test_command_list = length_finder(data, test_start_coordinate, temp_start_coordinate)
                if test_succesful:
                    if min_command is None or (len(test_command_list) + 1) < len(min_command):
                        min_command = ["U"] + test_command_list
            if is_down_open:
                test_start_coordinate = (temp_start_coordinate[0] + 1, temp_start_coordinate[1])
                test_succesful, test_command_list = length_finder(data, test_start_coordinate, temp_start_coordinate)
                if test_succesful:
                    if min_command is None or (len(test_command_list) + 1) < len(min_command):
                        min_command = ["D"] + test_command_list
            if is_left_open:
                test_start_coordinate = (temp_start_coordinate[0], temp_start_coordinate[1] - 1)
                test_succesful, test_command_list = length_finder(data, test_start_coordinate, temp_start_coordinate)
                if test_succesful:
                    if min_command is None or (len(test_command_list) + 1) < len(min_command):
                        min_command = ["L"] + test_command_list
            if is_right_open:
                test_start_coordinate = (temp_start_coordinate[0], temp_start_coordinate[1] + 1)
                test_succesful, test_command_list = length_finder(data, test_start_coordinate, temp_start_coordinate)
                if test_succesful:
                    if min_command is None or (len(test_command_list) + 1) < len(min_command):
                        min_command = ["R"] + test_command_list

            if min_command is not None:
                return True, command_list + min_command

            return False, command_list


def day10part1():
    raw_data = data_loader()
    if len(raw_data) < 2:
        raise Exception("Data is empty")

    start_coordinates = []
    for index, element in enumerate(raw_data[1]):
        if element == "@":
            print(f"Start location found on 1,{index} ")
            start_coordinates.append((1, index))

    coordinate_command_lengths = []
    for coordinate in start_coordinates:
        _, commands = length_finder(raw_data, coordinate)
        print(commands)
        coordinate_command_lengths.append(len(commands))

    result = 0
    for length in coordinate_command_lengths:
        result += length

    print("\n\nFewest instructions:", result)
    multiplied_result = result
    backup_results = [72, 116, 76, 140, 784]
    if len(backup_results) > 0:
        for backup in backup_results:
            multiplied_result *= backup
    print("\n\nMultiplied results:", multiplied_result)

    # the result of part 1 is saved in Datas/day10_result_part1.txt


OPERATORS = {
    "U": (-1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1),
}


def stepper(data: list[str], location: tuple[int, int], operator: str) -> tuple[int, int]:
    r, c = location
    if data[r][c] == "S":
        return r, c

    dr, dc = OPERATORS[operator]
    nr, nc = r + dr, c + dc
    if 0 <= nr < len(data) and 0 <= nc < len(data[0]) and data[nr][nc] != "#":
        return nr, nc

    return r, c


def broadcast_command_finder(data: list[str], start_coordinates: list[tuple[int, int]]) -> list[str] | None:
    start_state = tuple(start_coordinates)
    if all(data[x][y] == "S" for x, y in start_state):
        return []

    queue = deque([start_state])
    visited = {start_state}
    parent: dict[tuple[tuple[int, int], ...], tuple[tuple[tuple[int, int], ...], str]] = {}

    while queue:
        state = queue.popleft()

        for operation in OPERATORS:
            next_state = tuple(stepper(data, (x, y), operation) for x, y in state)
            if next_state in visited:
                continue

            visited.add(next_state)
            parent[next_state] = (state, operation)

            if all(data[x][y] == "S" for x, y in next_state):
                path: list[str] = []
                current = next_state
                while current in parent:
                    previous_state, command = parent[current]
                    path.append(command)
                    current = previous_state
                path.reverse()
                print(len(visited), len(path))
                return path

            queue.append(next_state)

    return None


def day10part2():
    raw_data = data_loader()
    if len(raw_data) < 2:
        raise Exception("Data is empty")

    start_coordinates = []
    for index, element in enumerate(raw_data[1]):
        if element == "@":
            print(f"Start location found on 1,{index} ")
            start_coordinates.append((1, index))

    coordinate_command_lengths = []
    broadcast_command = broadcast_command_finder(raw_data, start_coordinates)
    print(broadcast_command)
    print(len(broadcast_command))

    multiplied_result = len(broadcast_command)
    backup_results = [25, 29, 82, 576]
    if len(backup_results) > 0:
        for backup in backup_results:
            multiplied_result *= backup
    print("\n\nMultiplied results:", multiplied_result)

    '''
    ['D', 'D', 'D', 'D', 'R', 'R', 'R', 'R']
    ['R', 'R', 'R', 'R', 'D', 'D', 'D', 'D']
    ['D', 'D', 'D', 'D', 'R', 'R', 'U', 'U', 'R', 'R', 'D', 'D']

    fewest
    R R R R D L L L L D D D D R R U U R R D D
    '''

    # the result of part 2 is saved in Datas/day10_result_part2.txt


if __name__ == "__main__":
    day10part1()
    day10part2()