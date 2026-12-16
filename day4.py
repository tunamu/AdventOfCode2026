ACTIVE_LIST = ["r","o","y","g","b","v","?"]

def data_loader() -> list:
    with open("Datas/day4_data.txt") as f:
        barcodes = [line.strip() for line in f.readlines()]

    return barcodes

def partial(tester:str, controller:str) -> bool:
    if len(tester) == 0 or len(controller) == 0:
        raise Exception("Invalid parameters")

    for char_idx in range(len(controller)):
        if tester[char_idx % len(tester)] != controller[char_idx] and tester[char_idx% len(tester)] != "?" and controller[char_idx] != "?":
            return False

        elif tester[char_idx % len(tester)] != controller[char_idx] and tester[char_idx% len(tester)] == "?" and controller[char_idx] != "?":
            updated = list(tester)
            updated[char_idx% len(tester)] = controller[char_idx]
            tester = "".join(updated)

    return True

def barcode_instruction_counter( data:str ) -> int:
    number_values =list(sorted(data))
    number_values = list(dict.fromkeys(number_values))

    if number_values.count("?")>0:
        number_values.remove("?")

    # if there is only one character the complete is 1
    if len(number_values) == 0 or len(number_values) == 1:
        return 1

    # Analysis parameters
    first_marks = 0
    last_marks = 0
    is_start = True
    is_end = True

    for idx in range(len(data)//2):
        if is_start and data[idx] == "?":
            first_marks += 1
        if is_end and data[-idx-1]=="?":
            last_marks += 1
        if is_start and data[idx] != "?":
            is_start = not is_start
        if is_end and data[-idx-1] != "?":
            is_end = not is_end

    main_characters = str(data[first_marks:len(data)-last_marks])

    # Repetition control for every line
    for length in range(1, len(main_characters)):
        piece = main_characters[:length]
        if piece in ACTIVE_LIST:
            ACTIVE_LIST.remove(piece)
        full, reminder = divmod(len(main_characters), length)
        # Completely match
        if piece * full + piece[:reminder] == main_characters:
            return len(piece)

        # Partial match
        if partial(tester = piece,controller = main_characters):
            return len(piece)

    return len(main_characters)

def day4part1():
    barcodes = data_loader()
    total_instructions = 0
    for barcode in barcodes:
        total_instructions+=barcode_instruction_counter(barcode)

    return total_instructions

def day4part2():
    barcodes = data_loader()
    total_barcode = ""
    for barcode in barcodes:
        total_barcode += barcode

    return barcode_instruction_counter(total_barcode)


if __name__ == "__main__":
    part_1_answer = day4part1()
    print(f"Part 1: {part_1_answer}")
    part_2_answer = day4part2()
    print(f"Part 2: {part_2_answer}")