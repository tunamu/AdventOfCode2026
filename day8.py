'''
Seed: mqgvswdt
Password start: 1243
Password length: 16
[[100000000001242, 't'], [100000000001243, 'd'], [100000000001244, 'd'], [100000000001245, 'g'], [100000000001246, 'v'], [100000000001247, 'm'], [100000000001248, 't'], [100000000001249, 'd'],
 [100000000001250, 'w'], [100000000001251, 's'], [100000000001252, 'q'], [100000000001253, 'g'], [100000000001254, 'm'], [100000000001255, 't'], [100000000001256, 'd'], [100000000001257, 'w']]
tddgvmtdwsqgmtdw
'''

import ast
FIRST_SEVENTEEN = ["m","q","g","v","s","w","d","t","m","g","q","s","v","g","d","w","s","v"]

def recursive_location_finder(value:int, length_list:list):
    if value < len(FIRST_SEVENTEEN):
        return FIRST_SEVENTEEN[value]

    temp_length_finder = value
    length_list_index = list()

    while temp_length_finder >= 0:
        if temp_length_finder > 100000000000000 :
            match = [(14142135,99999998250185)]
            #print("MATCH!")
            #print(match)
            length_list_index = match
            break

        else:
            match = [(k, v) for k, v in length_list if v == temp_length_finder]
            if match:
                #print("MATCH!")
                #print(match)
                length_list_index= match
                break

        temp_length_finder -= 1

    if not length_list_index:
        raise Exception("Length not found")

    k = length_list_index[0][0]
    temp_length_finder = length_list_index[0][1]

    # (2 * index) - 1 next_value
    # index - 1

    return recursive_location_finder(((2 * k) - (value-temp_length_finder)),length_list)

def day8part2():
    password_start = 1243
    password_length = 16

    # loop for finding i and length
    '''
    while True:
        string_len = 5+sum(range(i+1))
        if string_len > (100000000000000+ password_start + password_length):
            length = string_len
            break
        i += 1
    print(f"length: {length}")
    print(f"i: {i}")
    '''

    length_list = list()
    # Loop values that i saved to day8_data.txt
    '''
        a = 0
        length = 1000000000000
        while True:
            length_list.append((a,5+sum(range(a+1))))
            print(length_list)
            if 5+sum(range(a+1)) > length + password_start+password_length:
                break
            a +=1
        '''

    with open("Datas/day8_data.txt","r", encoding="utf-8") as f:
        length_list = ast.literal_eval(f.read())

    length_list.append((14142136,100000012392324))
    length_list.append((14142135,99999998250188))
    print("Length list created !!")
    #print(length_list)

    result_array = []

    for x in range(password_length):
        result_array.append([(100000000000000+ (password_start-1) + x),recursive_location_finder((100000000000000+ (password_start-1) + x),length_list)])
        #print("\n",result_array)

    print(result_array)

def day8part1():
    # for every step ve save the previous value
    # deleting the head values but keeping the indexes
    is_active = True
    seed = "mqgvswdt"
    password_start = 1243
    password_length = 16
    reverse_length = 1
    delete_count = 0

    while is_active:
        if  len(seed)+delete_count <= password_start+password_length:
            temp_string = seed[:reverse_length]
            temp_string = temp_string[::-1]
            seed = seed[1:]+temp_string
            delete_count += 1
            reverse_length += 1
        else:
            print("Part 1:",seed[password_start-delete_count-1:password_start+password_length-delete_count-1])
            is_active = False

if __name__ == '__main__':
    day8part1()
    day8part2()
