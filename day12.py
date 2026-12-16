from collections import deque
import heapq

LENGTH = 19
RECURSIVE_NUMBER = 8

# loads data and returns dictionary type
def data_loader() -> dict:
    with open("Datas/day12_data.txt") as f:
        lines = f.readlines()

    data = []
    room_name = ""
    recursive = []
    mundane = []
    for idx in range(0, len(lines), ((LENGTH + 1) * 2) + 3):
        if lines[idx].startswith("Room"):
            if room_name != "":
                raise Exception("Room name not allowed")
            room_name = lines[idx].split()[1][1]

            if lines[idx + 2] != "" and len(recursive) == 0:
                for i in range(LENGTH):
                    recursive.append(lines[idx + 2 + i].rstrip("\n"))

            if lines[idx + LENGTH + 3] != "" and len(mundane) == 0:
                for i in range(LENGTH):
                    mundane.append(lines[idx + LENGTH + 3 + i].rstrip("\n"))

        data.append((room_name, recursive, mundane))
        room_name = ""
        recursive = []
        mundane = []

    dict_data = {room_name: (recursive, mundane) for room_name, recursive, mundane in data}
    return dict_data

WAYS = [
    (0, -1),  # Left
    (0, 1),  # Right
    (-1, 0),  # Up
    (1, 0),  # Down
]

# for every element on dictionary return if sides match with path, and every path location and lengths
def room_path_binder(data: dict) -> dict:
    result_dict = {}

    for room_name, room_tables in data.items():
        mundane = room_tables[1]
        row_length = len(mundane)
        column_length = len(mundane[0]) if row_length > 0 else 0

        def is_side(x: int, y: int) -> bool:
            return (x == 0 or y == 0 or x == row_length - 1 or y == column_length - 1)

        side_dot_locations = [(x, y)
            for x in range(row_length)
            for y in range(column_length)
            if is_side(x, y) and mundane[x][y] == "."]

        connected_pairs = []
        seen_pairs = set()

        for start_location in side_dot_locations:
            visited = {start_location}
            queue = deque([(start_location[0], start_location[1], 0)])

            while queue:
                curr_x, curr_y, steps = queue.popleft()
                current_pos = (curr_x, curr_y)

                if current_pos != start_location and is_side(curr_x, curr_y):
                    pair = tuple(sorted((start_location, current_pos)))
                    if pair not in seen_pairs:
                        seen_pairs.add(pair)
                        connected_pairs.append((pair[0], pair[1], steps))

                for ways_x, ways_y in WAYS:
                    new_x, new_y = curr_x + ways_x, curr_y + ways_y
                    if 0 <= new_x < row_length and 0 <= new_y < column_length:
                        if mundane[new_x][new_y] == "." and (new_x, new_y) not in visited:
                            visited.add((new_x, new_y))
                            queue.append((new_x, new_y, steps + 1))

        is_way = len(connected_pairs) > 0
        result_dict[room_name] = (is_way, connected_pairs)

    return result_dict

# returns spesific table using input location
def coordinate_room_finder(location: tuple, data: dict) -> str:
    current_recursive = data["T"][0]
    remain_x = int(location[0])
    remain_y = int(location[1])
    if (remain_x >= LENGTH ** (RECURSIVE_NUMBER + 1)) or (remain_y >= LENGTH ** (RECURSIVE_NUMBER + 1)):
        raise Exception("Length error")

    for power_factor in range(RECURSIVE_NUMBER, 0, -1):
        x = remain_x // LENGTH**power_factor
        y = remain_y // LENGTH**power_factor
        current_recursive = data[current_recursive[x][y]][0]
        remain_x = remain_x % LENGTH**power_factor
        remain_y = remain_y % LENGTH**power_factor

    return current_recursive[remain_x][remain_y]

# recursive finds if the location has a path to right side
def recursive_path_finder( initial_location: tuple[int, int], data: dict, processed_data: dict, prev_location: tuple[int, int], total_length: int, max_length: int | None = None) -> tuple[bool, int]:
    location_room_number = coordinate_room_finder(initial_location, data)
    #print(initial_location, location_room_number)

    is_way, connected_pair_list = processed_data[location_room_number]
    #print(is_way, connected_pair_list, "\n")
    if is_way != True:
        return False, 0

    min_length = max_length

    # Tail elements: (current_cost, curr_location, curr_prev_location, visited_set)
    # (current_cost, curr_location, curr_prev_location)
    pq: list[tuple[int, tuple[int, int], tuple[int, int]]] = [
        (0, initial_location, prev_location)
    ]
    best_cost: dict[tuple[tuple[int, int], tuple[int, int]], int] = {
        (initial_location, prev_location): 0
    }

    while pq:
        current_cost, curr_loc, curr_prev_location = heapq.heappop(pq)

        if curr_loc == initial_location and current_cost > 0:
            continue
        if min_length is not None and current_cost >= min_length:
            continue

        if current_cost > best_cost.get((curr_loc, curr_prev_location), current_cost):
            continue

        curr_room_number = coordinate_room_finder(curr_loc, data)
        curr_is_way, curr_pair_list = processed_data[curr_room_number]
        if curr_is_way != True:
            continue

        for element in curr_pair_list:
            if curr_loc[1] == total_length - 1 and (
                    (element[0] == curr_prev_location and element[1] == (LENGTH // 2, LENGTH - 1))
                    or (element[1] == curr_prev_location and element[0] == (LENGTH // 2, LENGTH - 1))
            ):
                temp_length = current_cost + element[2]
                if min_length is None or temp_length < min_length:
                    min_length = temp_length
                continue

            connected_pairs = []
            if element[0] == curr_prev_location:
                connected_pairs.append((element[1], element[2]))
            elif element[1] == curr_prev_location:
                connected_pairs.append((element[0], element[2]))

            for pair, length in connected_pairs:
                next_loc = None
                next_prev_location = None

                if pair[1] == LENGTH - 1 and curr_loc[1] + 1 < total_length:
                    next_loc = (curr_loc[0], curr_loc[1] + 1)
                    next_prev_location = (LENGTH // 2, 0)
                elif pair[1] == 0 and curr_loc[1] - 1 >= 0:
                    next_loc = (curr_loc[0], curr_loc[1] - 1)
                    next_prev_location = (LENGTH // 2, LENGTH - 1)
                elif pair[0] == 0 and curr_loc[0] - 1 >= 0:
                    next_loc = (curr_loc[0] - 1, curr_loc[1])
                    next_prev_location = (LENGTH - 1, LENGTH // 2)
                elif pair[0] == LENGTH - 1 and curr_loc[0] + 1 < total_length:
                    next_loc = (curr_loc[0] + 1, curr_loc[1])
                    next_prev_location = (0, LENGTH // 2)

                if next_loc is not None:
                    is_end = True
                    remaining_length = length
                    temp_length = current_cost + remaining_length + 1
                    state = (next_loc, next_prev_location)

                    if state not in best_cost or temp_length < best_cost[state]:
                        best_cost[state] = temp_length
                        heapq.heappush(pq, (temp_length, next_loc, next_prev_location))

    if min_length is not None and min_length != max_length:
        return True, min_length

    return False, 0

# recursive algorithm but process values by 19x19 blocks so the O(n) runtime is smaller than recursive_path_finder_func
def next_level_processed_data(data: dict, current_processed: dict) -> dict:
    next_dict = {}
    mid = LENGTH // 2

    for room_name, room_tables in data.items():
        recursive_grid = room_tables[0]
        if not recursive_grid:
            next_dict[room_name] = (False, [])
            continue

        ports = [
            (mid, 0),
            (mid, LENGTH - 1),
            (0, mid),
            (LENGTH - 1, mid),
        ]

        connected_pairs = []

        for i in range(len(ports)):
            for j in range(i + 1, len(ports)):
                start_port = ports[i]
                goal_port = ports[j]

                start_cell = start_port
                start_room = recursive_grid[start_cell[0]][start_cell[1]]
                is_way, pair_list = current_processed.get(start_room, (False, []))
                if not is_way:
                    continue

                pq: list[tuple[int, tuple[int, int], tuple[int, int]]] = []
                best_cost: dict[tuple[tuple[int, int], tuple[int, int]], int] = {}

                local_start = (
                    (mid, 0) if start_port[1] == 0 else
                    (mid, LENGTH - 1) if start_port[1] == LENGTH - 1 else
                    (0, mid) if start_port[0] == 0 else
                    (LENGTH - 1, mid)
                )

                for element in pair_list:
                    exit_point = None
                    if element[0] == local_start:
                        exit_point = element[1]
                    elif element[1] == local_start:
                        exit_point = element[0]

                    if exit_point is None:
                        continue

                    seg_len = element[2]
                    ex, ey = exit_point
                    next_loc = None
                    next_prev_location = None

                    if ey == LENGTH - 1 and start_cell[1] + 1 < LENGTH:
                        next_loc = (start_cell[0], start_cell[1] + 1)
                        next_prev_location = (mid, 0)
                    elif ey == 0 and start_cell[1] - 1 >= 0:
                        next_loc = (start_cell[0], start_cell[1] - 1)
                        next_prev_location = (mid, LENGTH - 1)
                    elif ex == 0 and start_cell[0] - 1 >= 0:
                        next_loc = (start_cell[0] - 1, start_cell[1])
                        next_prev_location = (LENGTH - 1, mid)
                    elif ex == LENGTH - 1 and start_cell[0] + 1 < LENGTH:
                        next_loc = (start_cell[0] + 1, start_cell[1])
                        next_prev_location = (0, mid)

                    if next_loc is not None:
                        cost = seg_len + 1
                        state = (next_loc, next_prev_location)
                        if state not in best_cost or cost < best_cost[state]:
                            best_cost[state] = cost
                            heapq.heappush(pq, (cost, next_loc, next_prev_location))

                found_cost = None
                while pq:
                    current_cost, curr_loc, curr_prev_location = heapq.heappop(pq)
                    if found_cost is not None and current_cost >= found_cost:
                        break
                    if current_cost > best_cost.get((curr_loc, curr_prev_location), current_cost):
                        continue

                    curr_room = recursive_grid[curr_loc[0]][curr_loc[1]]
                    curr_is_way, curr_pair_list = current_processed.get(curr_room, (False, []))
                    if not curr_is_way:
                        continue

                    for element in curr_pair_list:
                        if (
                            (goal_port[1] == 0 and curr_loc[1] == 0 and (
                                (element[0] == curr_prev_location and element[1] == (mid, 0))
                                or (element[1] == curr_prev_location and element[0] == (mid, 0))
                            ))
                            or (goal_port[1] == LENGTH - 1 and curr_loc[1] == LENGTH - 1 and (
                                (element[0] == curr_prev_location and element[1] == (mid, LENGTH - 1))
                                or (element[1] == curr_prev_location and element[0] == (mid, LENGTH - 1))
                            ))
                            or (goal_port[0] == 0 and curr_loc[0] == 0 and (
                                (element[0] == curr_prev_location and element[1] == (0, mid))
                                or (element[1] == curr_prev_location and element[0] == (0, mid))
                            ))
                            or (goal_port[0] == LENGTH - 1 and curr_loc[0] == LENGTH - 1 and (
                                (element[0] == curr_prev_location and element[1] == (LENGTH - 1, mid))
                                or (element[1] == curr_prev_location and element[0] == (LENGTH - 1, mid))
                            ))
                        ):
                            total_seg = current_cost + element[2]
                            if found_cost is None or total_seg < found_cost:
                                found_cost = total_seg
                            continue

                        exit_point = None
                        if element[0] == curr_prev_location:
                            exit_point = element[1]
                        elif element[1] == curr_prev_location:
                            exit_point = element[0]

                        if exit_point is None:
                            continue

                        ex, ey = exit_point
                        next_loc = None
                        next_prev_location = None

                        if ey == LENGTH - 1 and curr_loc[1] + 1 < LENGTH:
                            next_loc = (curr_loc[0], curr_loc[1] + 1)
                            next_prev_location = (mid, 0)
                        elif ey == 0 and curr_loc[1] - 1 >= 0:
                            next_loc = (curr_loc[0], curr_loc[1] - 1)
                            next_prev_location = (mid, LENGTH - 1)
                        elif ex == 0 and curr_loc[0] - 1 >= 0:
                            next_loc = (curr_loc[0] - 1, curr_loc[1])
                            next_prev_location = (LENGTH - 1, mid)
                        elif ex == LENGTH - 1 and curr_loc[0] + 1 < LENGTH:
                            next_loc = (curr_loc[0] + 1, curr_loc[1])
                            next_prev_location = (0, mid)

                        if next_loc is not None:
                            temp_length = current_cost + element[2] + 1
                            state = (next_loc, next_prev_location)
                            if state not in best_cost or temp_length < best_cost[state]:
                                best_cost[state] = temp_length
                                heapq.heappush(pq, (temp_length, next_loc, next_prev_location))

                if found_cost is not None:
                    pair = tuple(sorted((start_port, goal_port)))
                    connected_pairs.append((pair[0], pair[1], found_cost))

        next_dict[room_name] = (len(connected_pairs) > 0, connected_pairs)

    return next_dict

def day12part1():
    data = data_loader()
    processed_data = room_path_binder(data)

    for _ in range(RECURSIVE_NUMBER):
        processed_data = next_level_processed_data(data, processed_data)

    top_grid = data["T"][0]
    mid = LENGTH // 2
    min_length = None

    for left_side_index in range(LENGTH):
        temp_location = (left_side_index, 0)
        location_room_number = top_grid[temp_location[0]][temp_location[1]]
        is_way, connected_pair_list = processed_data.get(location_room_number, (False, []))
        if not is_way:
            continue

        local_start = (mid, 0)
        pq: list[tuple[int, tuple[int, int], tuple[int, int]]] = []
        best_cost: dict[tuple[tuple[int, int], tuple[int, int]], int] = {}

        for element in connected_pair_list:
            exit_point = None
            if element[0] == local_start:
                exit_point = element[1]
            elif element[1] == local_start:
                exit_point = element[0]

            if exit_point is None:
                continue

            seg_len = element[2]
            ex, ey = exit_point
            next_loc = None
            next_prev_location = None

            if ey == LENGTH - 1 and temp_location[1] + 1 < LENGTH:
                next_loc = (temp_location[0], temp_location[1] + 1)
                next_prev_location = (mid, 0)
            elif ey == 0 and temp_location[1] - 1 >= 0:
                next_loc = (temp_location[0], temp_location[1] - 1)
                next_prev_location = (mid, LENGTH - 1)
            elif ex == 0 and temp_location[0] - 1 >= 0:
                next_loc = (temp_location[0] - 1, temp_location[1])
                next_prev_location = (LENGTH - 1, mid)
            elif ex == LENGTH - 1 and temp_location[0] + 1 < LENGTH:
                next_loc = (temp_location[0] + 1, temp_location[1])
                next_prev_location = (0, mid)

            if next_loc is not None:
                init_cost = seg_len + 1
                state = (next_loc, next_prev_location)
                if state not in best_cost or init_cost < best_cost[state]:
                    best_cost[state] = init_cost
                    heapq.heappush(pq, (init_cost, next_loc, next_prev_location))

        while pq:
            current_cost, curr_loc, curr_prev_location = heapq.heappop(pq)
            if min_length is not None and current_cost >= min_length:
                break
            if current_cost > best_cost.get((curr_loc, curr_prev_location), current_cost):
                continue

            curr_room_number = top_grid[curr_loc[0]][curr_loc[1]]
            curr_is_way, curr_pair_list = processed_data.get(curr_room_number, (False, []))
            if not curr_is_way:
                continue

            for element in curr_pair_list:
                if curr_loc[1] == LENGTH - 1 and (
                        (element[0] == curr_prev_location and element[1] == (mid, LENGTH - 1))
                        or (element[1] == curr_prev_location and element[0] == (mid, LENGTH - 1))
                ):
                    total_cost = current_cost + element[2]
                    if min_length is None or total_cost < min_length:
                        min_length = total_cost
                    continue

                exit_point = None
                if element[0] == curr_prev_location:
                    exit_point = element[1]
                elif element[1] == curr_prev_location:
                    exit_point = element[0]

                if exit_point is None:
                    continue

                ex, ey = exit_point
                next_loc = None
                next_prev_location = None

                if ey == LENGTH - 1 and curr_loc[1] + 1 < LENGTH:
                    next_loc = (curr_loc[0], curr_loc[1] + 1)
                    next_prev_location = (mid, 0)
                elif ey == 0 and curr_loc[1] - 1 >= 0:
                    next_loc = (curr_loc[0], curr_loc[1] - 1)
                    next_prev_location = (mid, LENGTH - 1)
                elif ex == 0 and curr_loc[0] - 1 >= 0:
                    next_loc = (curr_loc[0] - 1, curr_loc[1])
                    next_prev_location = (LENGTH - 1, mid)
                elif ex == LENGTH - 1 and curr_loc[0] + 1 < LENGTH:
                    next_loc = (curr_loc[0] + 1, curr_loc[1])
                    next_prev_location = (0, mid)

                if next_loc is not None:
                    temp_length = current_cost + element[2] + 1
                    state = (next_loc, next_prev_location)
                    if state not in best_cost or temp_length < best_cost[state]:
                        best_cost[state] = temp_length
                        heapq.heappush(pq, (temp_length, next_loc, next_prev_location))

    print(f"Answer: {min_length}")

if __name__ == "__main__":
    day12part1()