import os

def day1():
    # importing the dataset
    numbers = []
    with open("Datas/day1_data.txt", "r") as f:
        for line in f:
            numbers.append(int(line))

    print("Data Loaded:",numbers)

    # sorting the data
    numbers.sort()

    # save every different values into number_values
    number_values = list(dict.fromkeys(numbers))

    # for every numbers repeatition
    number_repetitions = []
    for value in number_values:
        number_repetitions.append(numbers.count(value))

    # selecting the max 3 values
    max_repetitions = list(number_repetitions)

    # For part 1
    max_repetitions.sort()
    max_3 = max_repetitions[:3]
    print("Max 3 repeated values are: ",max_3)

    # For part 2
    max_repetitions.sort(reverse=True)
    min_3 = max_repetitions[:3]
    print("Least 3 repeated values are: ", max_3)

    # multiply these values to find the answer
    min_result = 1
    max_result = 1
    print(len(number_repetitions))
    for i in range(len(number_repetitions)):
        if number_repetitions[i] in min_3:
            min_result = min_result * number_values[i]
        if number_repetitions[i] in max_3:
            max_result = max_result * number_values[i]

    print(f"Part 1: {min_result}")
    print(f"Part 2: {max_result}")

if __name__ == '__main__':
    day1()

