from logging import setLogRecordFactory


def data_loader()->list():
    with open('Datas/day7_data.txt') as f:
        lines = f.readlines()
    return lines

memory = []

def finder_algorithm(destination:str, data:list, past_item_line:list() = None)->list:
    search_line = []

    if past_item_line is not None:
        for index, item in enumerate(data):
            if item[0] == destination and item != past_item_line:
                search_line = data[index]
                break
    else:
        for index, item in enumerate(data):
            if item[0] == destination:
                search_line = data[index]
                break

    if  search_line and search_line[2] == "at":
        # A is at 10606,13707
        if not any(key == search_line[0] for key, _ in memory):
            coordinate = search_line[3].split(",")
            memory.append([search_line[0], [int(coordinate[0]),int(coordinate[1])]])
            #print(f"{search_line[0]}, {[coordinate[0],coordinate[1]]} SAVED!")

    elif search_line and search_line[3] == "from":
        # B is +17,-161 from A
        # First if A exist check
        if not any(key == search_line[4] for key, _ in memory):
            finder_algorithm(destination=search_line[4], data=data)

        # Calculate the difference and save
        if not any(key == search_line[0] for key, _ in memory):
            from_coordinate = []
            for (key, value) in memory:
                if key == search_line[4]:
                    from_coordinate = value

            if not from_coordinate:
                raise Exception("ERROR at line 48")
            coordinate = search_line[2].split(",")

            new_x = int(from_coordinate[0]) + int(coordinate[0])
            new_y = int(from_coordinate[1]) + int(coordinate[1])
            memory.append([search_line[0], [new_x,new_y]])
            #print(f"{search_line[0]}, {[from_coordinate[0],from_coordinate[1]]} SAVED!")

    elif search_line and search_line[2] == "between":
        # D is between E and B
        # First if E exist check
        if not any(key == search_line[3] for key, _ in memory):
            finder_algorithm(destination=search_line[3], data=data)

        # B check
        if not any(key == search_line[5] for key, _ in memory):
            finder_algorithm(destination=search_line[5], data=data)

        # find those coordinates
        first_coordinate = []
        second_coordinate = []

        for (key, value) in memory:
            if key == search_line[3]:
                first_coordinate = value

            if key == search_line[5]:
                second_coordinate = value

        if not first_coordinate or not second_coordinate:
            raise Exception("ERROR at line 78")

        # Calculate the middle point and save as D
        middle_coordinate = [(x+y)//2 for x,y in zip(first_coordinate, second_coordinate)]
        memory.append([search_line[0], [int(middle_coordinate[0]),int(middle_coordinate[1])]])
        #print(f"{search_line[0]}, {[middle_coordinate[0], middle_coordinate[1]]} SAVED!")

    else:
        finder_algorithm_part_2(destination=destination, data=data)

def finder_algorithm_part_2(destination:str, data:list)->list:
    # PART 2 UPDATES
    print("finder_algorithm_part_2")
    search_line = []
    # B is +17,-161 from A
    # Look for A point
    for index, item in enumerate(data):
        if len(item) == 5 and item[4] == destination:
            search_line = data[index]
            break

    #print(search_line)

    if search_line and search_line[3] == "from":
        # B is +17,-161 from A
        # First if A exist check
        if not any(key == search_line[0] for key, _ in memory):
            finder_algorithm(destination=search_line[0], data=data, past_item_line=search_line)

        # Calculate the difference and set the B value
        if not any(key == search_line[0] for key, _ in memory):
            from_coordinate = []

            for (key, value) in memory:
                if key == search_line[4]:
                    from_coordinate = value

            if not from_coordinate:
                raise Exception("ERROR at line 116")

            coordinate = search_line[2].split(",")
            new_x = int(from_coordinate[0]) - int(coordinate[0])
            new_y = int(from_coordinate[1]) - int(coordinate[1])
            memory.append([search_line[0], [new_x, new_y]])
            #print(f"{search_line[0]}, {[new_x, new_y]} SAVED!")

    # # D is between E and B
    # E or B is destination check
    for index, item in enumerate(data):
        if len(item) == 6 and (item[3] == destination or item[5] == destination):
            search_line = data[index]
            break

    print(search_line)

    if search_line and search_line[2] == "between":
        # D is between E and B
        # E check
        if not any(key == search_line[0] for key, _ in memory):
            finder_algorithm(destination=search_line[3], data=data, past_item_line=search_line)

        # B check
        other = search_line[3]
        if search_line[3] == destination:
            other = search_line[5]

        if not any(key == other for key, _ in memory):
            finder_algorithm(destination=other, data=data, past_item_line=search_line)

        # take those coordinates
        first_coordinate = []
        other_coordinate = []

        for (key, value) in memory:
            if key == search_line[0]:
                first_coordinate = value

            if key == other:
                second_coordinate = value

        if not first_coordinate or not second_coordinate:
            raise Exception("ERROR at line 153")

        # Save the middle as D
        new_x = int(first_coordinate[0]) + (int(first_coordinate[0]) - int(other_coordinate[0]))
        new_y = int(first_coordinate[1]) + (int(first_coordinate[1]) - int(other_coordinate[1]))
        memory.append([other, [new_x, new_y]])
        #print(f"{other}, {new_x, new_y} SAVED!")

def day7part1():
    data = data_loader()
    splitted_data = [lines.strip().split(" ") for lines in data if lines.strip()]

    destination = "SHOVEL"
    finder_algorithm(destination=destination, data=splitted_data)

    for (name, place) in memory:
            if name == destination:
                print(name , place)

if __name__ == '__main__':
    day7part1()