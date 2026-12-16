# CONSTANTS
ROAD = ["r","o","y","g","b","v","r","o","y","g","b","v"]
NEW_PATH = ["r","v","b","g","y","o"]
INPUT_CODE = "byvryoororyvbvrryrroyoovrrvvorroybryrvorbobyooyyrorvyvvovoboroyoyoyovobovorvyrorbovryvvoryrvyoorvroooyyvyyyrvobbovoyorrroobryovoborvrvyrororbvoryrvyyrrrbborovryvovbyoyryoyyyrobbovrbbyrrvovrooorvoooorovboorbrvbroorvyrbbyoyyyrrbvyyyryvyrovrbrbryrobbvbroovovvyoyyryyvbryvybororooryooyorrrorvyovooyyyryvobrrvyrvvoovoyvobobyvvybryrooryorbvryborbvbooorrrbyobovrroyoovroborrvbyyybbrobbrrvroovvoovororrbbbyoyyobobyryrbryryorvbvorvrvoybrryoorrryrvoooyyoyvrobroyoyvbyyryoryvobyobbyobvvybrrbrvvvorvyrrbyvoorbyyoroorvbyovooorrryborryboorbybybyrbobrorroyrryooyooyborrbbobooroyboroybvrorororrvrrrbooooyobryyvvoroovyboyrrbyyoyvyooborovrrvboobovryovovbrvororoobobbryorrybboborryyoryryrvrryoyobryrybbrobryryrrovyyryvvoorboroyrroyboovovorryrybboybooyboobboyrrrrooyrorvyrrvyrvvoooovrvrrbrobbryoyrrrvvorryorrrrvorbyyoobrrvrboobvoyoyrbooryrbvbrobvoyyyovyoorvvvyovroobryorvbborvyoyrryyorrvoboyooyobvbryorryrvbyororryrvyyobvrroroorroovryryvbyvroyyyvoyoyryoryoyrbrvryyvboyyorvrrovorryovbryoobboyryrrbvrbybbbooobbvobbrvyyovry"

# For finding the distance between two points
def distance_finder(starting_point:str, finishing_point:str) -> int:
    if starting_point not in ROAD or finishing_point not in ROAD:
        raise Exception("Invalid input")

    elif starting_point == finishing_point:
        return 6

    else:
        distance = 0
        is_active = False
        for element in ROAD:
            if starting_point == element and is_active == False:
                is_active = True

            elif finishing_point == element and is_active == True:
                distance += 1
                break

            elif is_active == True:
                distance += 1

        return distance


def day2part1():
    total_distance = distance_finder(ROAD[0],INPUT_CODE[0])

    for idx in range(len(INPUT_CODE)-1):
        total_distance += distance_finder(INPUT_CODE[idx], INPUT_CODE[idx+1])

    print(f"Part 1 Result: {total_distance}")

def day2part2():
    rearranged_distance = 0
    last_point = ""

    for char in range(len(NEW_PATH)):
        if char == 0:
            rearranged_distance += INPUT_CODE.count(NEW_PATH[char]) * 6
            last_point = NEW_PATH[char]

        elif INPUT_CODE.count(NEW_PATH[char]) != 0:
            rearranged_distance += (distance_finder(last_point, NEW_PATH[char]))
            rearranged_distance += (INPUT_CODE.count(NEW_PATH[char])-1) * 6
            last_point = NEW_PATH[char]

    print(f"Part 2 Result: {rearranged_distance}")

if __name__ == '__main__':
    day2part1()
    day2part2()
