import math

class Point:
    point_value: int
    neighbors: list[int]
    coordinates: tuple[int,int]

    def __init__(self, point_value:int, neighbors: Optional[list[int]] = None , coordinates: Optional[tuple[int,int]] = None):
        self.point_value = point_value
        self.neighbors = []
        self.coordinates = coordinates
        if neighbors != None and  len(neighbors) > 0 :
            for neighbor in neighbors:
                if neighbor not in self.neighbors:
                    self.neighbors.append(neighbor)

    def add_neighbor(self, neighbor:int) -> None:
        if neighbor not in self.neighbors:
            self.neighbors.append(neighbor)

    def remove_neighbor(self, neighbor:int) -> None:
        if neighbor in self.neighbors:
            self.neighbors.remove(neighbor)
        else:
            raise ValueError("No neighbor found")

    def set_coordinates(self, coordinates:tuple[int,int]) -> None:
        self.coordinates = coordinates

def splitter(input:str)-> tuple(int,list[int]):
    splitted_input = input.split("-")
    point_value = int(splitted_input[0])
    neighbors = [int(x) for x in list(splitted_input[1].split(",")) if x.strip()]
    return point_value, neighbors

def data_loader() -> tuple(list[Point], list[int]):
    point_list: list(Point) = []
    point_values: list[int] = []

    with open("Datas/day6_data.txt.txt") as f:
        locations_datas = f.readlines()

    # Class Loader
    for location in locations_datas:
        point_value, neighbors = splitter(location)

        if point_value in point_values:
            idx = point_values.index(point_value)
            for neighbor in neighbors:
                point_list[idx].add_neighbor(neighbor)
        else:
            new_point = Point(point_value, neighbors)
            point_list.append(new_point)
            point_values.append(point_value)
        for neighbor in neighbors:
            if neighbor in point_values:
                idx = point_values.index(neighbor)
                point_list[idx].add_neighbor(point_value)
            else:
                new_point = Point(neighbor, [point_value])
                point_list.append(new_point)
                point_values.append(neighbor)

    return point_list, point_values

def day6part1(point_list:list[Point], point_values:list[int]) -> int:
    # Class Demolisher
    # burda ikili bağ kalmayana kadar ikili kırıp bağlılarından silicez
    is_demolish_active = True
    max_multiplier = math.sqrt(len(point_values))-1
    multiplier = 1
    while is_demolish_active:
        point_with_two_neighbors = [point for point in point_list if len(point.neighbors) == 2]
        point_with_one_neighbors = [point for point in point_list if len(point.neighbors) == 1]
        if point_with_two_neighbors and (len(point_with_two_neighbors)+len(point_with_one_neighbors)) == 4*multiplier:
            for point in point_with_two_neighbors:
                for neighbor in point.neighbors:
                    neighbor_idx = point_values.index(neighbor)
                    point_list[neighbor_idx].remove_neighbor(point.point_value)

                point_list.remove(point)
                point_values.remove(point.point_value)
            for point in point_with_one_neighbors:
                for neighbor in point.neighbors:
                    neighbor_idx = point_values.index(neighbor)
                    point_list[neighbor_idx].remove_neighbor(point.point_value)

                point_list.remove(point)
                point_values.remove(point.point_value)
            multiplier += 1
        else:
            is_demolish_active = False

    is_demolish_active = True
    multiplier -= 1

    while is_demolish_active:
        point_with_two_neighbors = [point for point in point_list if len(point.neighbors) == 2]
        point_with_one_neighbors = [point for point in point_list if len(point.neighbors) == 1]

        if point_with_two_neighbors and (len(point_with_two_neighbors)+len(point_with_one_neighbors)) == 4*multiplier:
            for point in point_with_two_neighbors:
                for neighbor in point.neighbors:
                    neighbor_idx = point_values.index(neighbor)
                    point_list[neighbor_idx].remove_neighbor(point.point_value)

                point_list.remove(point)
                point_values.remove(point.point_value)
            for point in point_with_one_neighbors:
                for neighbor in point.neighbors:
                    neighbor_idx = point_values.index(neighbor)
                    point_list[neighbor_idx].remove_neighbor(point.point_value)

                point_list.remove(point)
                point_values.remove(point.point_value)

            multiplier -= 1
        else:
            is_demolish_active = False

    # eğer whiledan sonra birse direkt return
    if len(point_values) == 1:
        return point_values[0]

    for elements in point_list:
        print(len(elements.neighbors),elements.point_value, elements.neighbors)

    # tekil bağlı olanları koparıyorum
    is_demolish_active = True
    while is_demolish_active:
        point_with_one_neighbors = [point for point in point_list if len(point.neighbors) == 1]
        if point_with_one_neighbors and len(point_with_one_neighbors) != len(point_values):
            for point in point_with_one_neighbors:
                for neighbor in point.neighbors:
                    neighbor_idx = point_values.index(neighbor)
                    point_list[neighbor_idx].remove_neighbor(point.point_value)

                point_list.remove(point)
                point_values.remove(point.point_value)

        else:
            is_demolish_active = False

    # eğer whiledan sonra birse direkt return
    if len(point_values) == 1:
        return point_values[0]
    elif len(point_values) % 2 == 1:
        return point_values[(len(point_values) // 2 )]
    else:
        return point_values[len(point_values) // 2]

def day6part2(point_list:list[Point], point_values:list[int]) -> list[int][int]:

    point_with_two_neighbors = [point for point in point_list if len(point.neighbors) == 2]
    if len(point_with_two_neighbors) != 4:
        raise Exception("not acceptiable")


    point_with_two_neighbors[1].set_coordinates((0,0))
    visualised_numbers = list()
    visualised_numbers.append(point_with_two_neighbors[1].point_value)
    neighbor_list = list()
    neighbor_list.append(point_with_two_neighbors[1].neighbors)
    first_neighbor_idx = point_values.index(neighbor_list[0][0])
    point_list[first_neighbor_idx].set_coordinates((0,1))
    second_neighbor_idx = point_values.index(neighbor_list[0][1])
    point_list[second_neighbor_idx].set_coordinates((1, 0))
    neighbor_list.clear()

    remove_value = point_with_two_neighbors[1].point_value
    first_neighbors = point_list[first_neighbor_idx].neighbors
    first_neighbors.remove(remove_value)
    neighbor_list.append(first_neighbors)
    visualised_numbers.append(point_list[first_neighbor_idx].point_value)
    second_neighbors = point_list[second_neighbor_idx].neighbors
    second_neighbors.remove(remove_value)
    neighbor_list.append(second_neighbors)
    visualised_numbers.append(point_list[second_neighbor_idx].point_value)
    parent_coordinates = [[0,1],[1,0]]

    coordinate_generator = True

    while coordinate_generator:
        #print("Proccessing...")

        #print(neighbor_list)
        #print(parent_coordinates)

        temp_neighbor_list = list()
        temp_parent_coordinates = list()
        for idx in range(0,len(neighbor_list)-1):
            if len(neighbor_list[idx]) > 2 or len(neighbor_list[idx+1]) > 2:
                raise Exception("not acceptiable")

            intersect_set = set(neighbor_list[idx]).intersection(set(neighbor_list[idx+1]))
            if len(intersect_set) > 1:
                raise Exception("not acceptiable")

            intersect_idx = point_values.index(intersect_set.pop())
            max_coords = [max(col) for col in zip(*parent_coordinates[idx:idx+2])]
            point_list[intersect_idx].set_coordinates((max_coords))
            #print(point_list[intersect_idx].point_value, point_list[intersect_idx].coordinates)

            neighbor_list[idx].remove(point_list[intersect_idx].point_value)
            if len(neighbor_list[idx])>0:
                primary_idx = point_values.index(neighbor_list[idx][0])
                # [1,2] - [2,2] karşılaştırması
                if max_coords[0] == parent_coordinates[idx][0]:
                    point_list[primary_idx].set_coordinates((parent_coordinates[idx][0]+1,parent_coordinates[idx][1]))
                else:
                    point_list[primary_idx].set_coordinates((parent_coordinates[idx][0],parent_coordinates[idx][1]+1))
                #print(point_list[primary_idx].point_value, point_list[primary_idx].coordinates)

            neighbor_list[idx+1].remove(point_list[intersect_idx].point_value)
            if len(neighbor_list[idx+1])>0:
                secondary_idx = point_values.index(neighbor_list[idx+1][0])

                # [2,1] - [2,2] karşılaştırması
                if max_coords[0] == parent_coordinates[idx+1][0]:
                    point_list[secondary_idx].set_coordinates((parent_coordinates[idx+1][0]+1,parent_coordinates[idx+1][1]))
                else:
                    point_list[secondary_idx].set_coordinates((parent_coordinates[idx+1][0],parent_coordinates[idx+1][1]+1))
                #print(point_list[secondary_idx].point_value, point_list[secondary_idx].coordinates)

            if len(neighbor_list[idx])>0 and point_list[primary_idx].point_value not in visualised_numbers:
                visualised_numbers.append(point_list[primary_idx].point_value)
                primary_neighbors = [x for x in point_list[primary_idx].neighbors if x not in visualised_numbers]
                temp_neighbor_list.append(primary_neighbors)
                temp_parent_coordinates.append(point_list[primary_idx].coordinates)
            if point_list[intersect_idx].point_value not in visualised_numbers:
                visualised_numbers.append(point_list[intersect_idx].point_value)
                intersect_neighbors = [x for x in point_list[intersect_idx].neighbors if x not in visualised_numbers]
                temp_neighbor_list.append(intersect_neighbors)
                temp_parent_coordinates.append(point_list[intersect_idx].coordinates)
            if len(neighbor_list[idx+1])>0 and point_list[secondary_idx].point_value not in visualised_numbers:
                visualised_numbers.append(point_list[secondary_idx].point_value)
                secondary_neighbors = [x for x in point_list[secondary_idx].neighbors if x not in visualised_numbers]
                temp_neighbor_list.append(secondary_neighbors)
                temp_parent_coordinates.append(point_list[secondary_idx].coordinates)



        if len(visualised_numbers) == len(point_values) or len(temp_neighbor_list) == 1 or len(neighbor_list)==1:
            coordinate_generator = False
        else:
            neighbor_list.clear()
            neighbor_list = temp_neighbor_list
            parent_coordinates.clear()
            parent_coordinates = temp_parent_coordinates


    squire_size = int(math.sqrt(len(point_values)))
    coordinate_values = [[None for _ in range(int(squire_size))] for _ in range(int(squire_size))]
    for i in range(0,squire_size**2):
        number = (point_values[i])
        #print(i, number)
        #print(point_list[i].coordinates)
        x,y = point_list[i].coordinates[0], point_list[i].coordinates[1]
        coordinate_values[x][y] = point_values[i]

    return coordinate_values

if __name__ == "__main__":
    point_list, point_values = data_loader()
    #result_1 = day6part1(point_list,point_values)
    #print(result_1)
    result_2 = day6part2(point_list, point_values)
    for row in result_2:
        print(row)

    for i in range(0,41):
        for j in range(0,41):
            if result_2[i][j] == 1:
                print(f"1 COORDINATES at row:{i}, column:{j}")
            elif result_2[i][j] == 2:
                print(f"2 COORDINATES at row:{i}, column:{j}")
            elif result_2[i][j] == 3:
                print(f"3 COORDINATES at row:{i}, column:{j}")
            elif result_2[i][j] == 2026:
                print(f"2026 COORDINATES at row:{i}, column:{j}")

# Visualised the every point with neighbors
'''
[1136, 555, 628, 289, 58, 971, 1172, 89, 1007, 534, 1460, 523, 1331, 837, 1562, 829, 1044, 282, 992, 154, 500, 367, 297, 104, 86, 950, 112, 1295, 349, 1035, 1615, 307, 4, 885, 629, 1432, 1398, 24, 1391, 1349, 491]
[1341, 827, 513, 577, 385, 331, 1214, 908, 327, 1379, 1245, 1458, 696, 328, 733, 1576, 218, 1566, 845, 678, 144, 986, 512, 83, 1585, 45, 1265, 276, 697, 78, 1675, 1231, 519, 33, 1418, 603, 1039, 459, 453, 633, 1586]
[1390, 748, 1280, 197, 573, 610, 995, 194, 311, 653, 571, 900, 623, 5, 488, 920, 619, 695, 597, 977, 1355, 959, 745, 922, 84, 35, 1067, 1200, 944, 1637, 1285, 1154, 1623, 36, 164, 1271, 1249, 1348, 1240, 51, 1666]
[1204, 1071, 857, 1347, 572, 1072, 56, 18, 1519, 325, 1186, 998, 1403, 1243, 273, 608, 486, 570, 928, 1665, 225, 648, 316, 201, 1444, 467, 1662, 27, 636, 1179, 680, 1161, 528, 1263, 892, 657, 6, 386, 375, 1608, 1548]
[868, 226, 1045, 429, 1487, 1523, 454, 1095, 1464, 3, 1359, 1428, 131, 246, 728, 541, 1215, 875, 923, 160, 404, 1099, 1339, 793, 1491, 1584, 465, 1572, 369, 1415, 707, 659, 1316, 806, 65, 699, 1073, 975, 398, 300, 412]
[57, 643, 1446, 984, 1202, 485, 1300, 1194, 379, 475, 947, 1564, 185, 1272, 1493, 456, 871, 932, 235, 49, 109, 341, 422, 890, 942, 396, 1062, 390, 1330, 1344, 1169, 305, 1370, 1134, 1308, 1457, 1492, 1342, 286, 12, 181]
[1375, 440, 686, 836, 1676, 34, 1131, 1579, 1225, 127, 661, 918, 1189, 1473, 1612, 883, 394, 237, 831, 622, 1060, 290, 1538, 729, 1010, 1319, 1151, 770, 1013, 582, 438, 996, 961, 1159, 1005, 477, 956, 1329, 1063, 1171, 351]
[948, 1626, 1389, 38, 989, 1489, 556, 734, 116, 376, 772, 1115, 931, 73, 849, 270, 66, 81, 1103, 499, 106, 31, 1291, 547, 962, 1490, 1399, 1323, 1199, 1377, 158, 761, 621, 142, 1424, 1498, 1358, 1049, 1313, 886, 321]
[366, 1128, 1441, 399, 1582, 642, 982, 1408, 470, 746, 291, 671, 1117, 1552, 668, 381, 432, 284, 712, 798, 1621, 463, 263, 1284, 1164, 792, 148, 1366, 833, 1411, 177, 732, 780, 478, 1137, 1210, 11, 103, 1201, 645, 1595]
[60, 1652, 515, 332, 220, 743, 882, 114, 637, 851, 817, 1105, 828, 95, 48, 830, 946, 1499, 135, 59, 162, 774, 782, 314, 652, 1362, 161, 1354, 348, 219, 14, 1455, 449, 1093, 1496, 1196, 1504, 785, 865, 1019, 1303]
[180, 704, 1050, 539, 1101, 128, 1148, 972, 439, 537, 149, 441, 912, 1414, 1618, 1482, 740, 410, 182, 1546, 1162, 863, 26, 742, 334, 1006, 542, 1041, 1033, 914, 846, 1577, 279, 520, 1640, 1234, 909, 1434, 1642, 953, 902]
[1066, 1247, 1528, 662, 452, 1536, 1326, 566, 963, 1177, 1011, 1563, 967, 61, 809, 579, 1070, 1578, 881, 1345, 737, 919, 288, 139, 1258, 777, 1237, 53, 656, 261, 899, 496, 118, 1236, 604, 430, 1535, 418, 1353, 1549, 1527]
[1023, 93, 1644, 1304, 1140, 1610, 171, 68, 1568, 934, 927, 435, 1397, 1672, 447, 943, 1650, 121, 703, 1667, 243, 1065, 1421, 1251, 1361, 320, 1553, 1144, 567, 509, 232, 1008, 250, 1068, 991, 787, 1082, 1047, 69, 1481, 1661]
[884, 487, 907, 514, 1, 979, 1112, 893, 781, 1513, 815, 445, 1420, 280, 37, 701, 471, 120, 397, 1547, 630, 1627, 16, 281, 933, 543, 1512, 256, 298, 874, 1394, 337, 627, 741, 493, 805, 736, 710, 451, 63, 1183]
[1423, 688, 221, 747, 1030, 299, 997, 214, 1517, 210, 1268, 2026, 945, 1555, 1057, 835, 533, 285, 326, 1220, 1622, 674, 1328, 184, 917, 457, 804, 926, 1318, 717, 562, 304, 896, 1223, 966, 151, 1507, 71, 1371, 1027, 1352]
[1048, 858, 1433, 309, 1405, 649, 596, 807, 1520, 1116, 1312, 698, 752, 178, 1465, 964, 498, 955, 145, 1485, 1322, 585, 726, 173, 183, 1429, 1452, 1173, 1046, 850, 1178, 586, 788, 155, 8, 1043, 166, 1442, 1606, 254, 856]
[551, 1207, 157, 583, 1120, 442, 1145, 616, 82, 826, 808, 108, 1302, 207, 175, 1053, 764, 1514, 238, 362, 1055, 976, 1163, 1078, 843, 1147, 19, 1340, 77, 518, 1440, 1670, 152, 1533, 262, 1364, 911, 640, 255, 598, 187]
[1680, 249, 1321, 1645, 313, 631, 392, 936, 1508, 665, 771, 803, 1083, 1484, 879, 17, 198, 1185, 1203, 193, 667, 766, 323, 1009, 605, 426, 260, 1668, 811, 378, 46, 654, 1167, 278, 720, 530, 1058, 538, 25, 67, 526]
[264, 1646, 1653, 941, 215, 692, 1633, 1334, 1336, 268, 1443, 1641, 1557, 1024, 783, 1500, 503, 377, 1479, 1419, 778, 7, 832, 545, 319, 960, 1025, 590, 466, 1529, 167, 1238, 602, 823, 1453, 669, 1456, 739, 113, 360, 1526]
[1090, 1250, 105, 1206, 312, 1107, 1400, 1051, 1327, 939, 888, 1102, 714, 1467, 257, 1581, 1388, 1480, 395, 29, 126, 317, 1470, 206, 1454, 716, 1227, 123, 55, 388, 353, 227, 192, 675, 1522, 364, 409, 222, 1160, 374, 866]
[1409, 1232, 887, 1166, 462, 501, 548, 1437, 267, 1146, 1664, 208, 163, 476, 1034, 196, 693, 872, 1583, 860, 1360, 420, 1217, 609, 1663, 147, 1516, 1448, 483, 443, 673, 578, 958, 1488, 213, 664, 765, 10, 1205, 1392, 150]
[234, 1104, 1253, 1658, 1589, 1430, 258, 906, 1248, 90, 1613, 974, 1656, 96, 965, 1463, 450, 593, 557, 425, 901, 1165, 721, 1471, 940, 1518, 1462, 1031, 266, 1466, 611, 415, 506, 898, 1182, 1299, 1402, 1143, 433, 132, 1077]
[119, 711, 1396, 1305, 1277, 1294, 1659, 612, 1286, 1560, 580, 212, 468, 179, 522, 715, 1616, 345, 993, 464, 1554, 1226, 1259, 52, 1401, 626, 1267, 252, 853, 1135, 1290, 1056, 1438, 1224, 913, 635, 190, 821, 524, 168, 646]
[23, 970, 393, 124, 189, 1110, 176, 1317, 894, 1175, 437, 1617, 1315, 1374, 1596, 505, 489, 30, 253, 419, 1449, 877, 301, 461, 1197, 1254, 546, 1307, 1383, 800, 525, 587, 1054, 330, 574, 731, 980, 795, 820, 599, 365]
[676, 1561, 1218, 1357, 1631, 335, 568, 1524, 1275, 895, 274, 389, 1000, 1028, 510, 749, 15, 455, 768, 1069, 1127, 1246, 75, 658, 480, 1376, 1483, 1278, 1003, 130, 431, 1020, 283, 387, 1187, 994, 1029, 269, 825, 762, 905]
[569, 681, 97, 1132, 634, 1075, 1636, 1539, 1558, 170, 1346, 1337, 1287, 217, 1195, 1372, 233, 563, 1545, 1381, 1021, 1459, 1625, 527, 564, 796, 427, 248, 987, 705, 1634, 22, 1081, 380, 1624, 847, 1635, 891, 416, 1001, 172]
[1100, 295, 224, 352, 287, 1121, 876, 1643, 474, 818, 1380, 1126, 1605, 1601, 39, 730, 855, 679, 1015, 1257, 651, 100, 308, 1211, 1671, 272, 1534, 1477, 1255, 840, 497, 28, 492, 391, 1298, 638, 938, 852, 245, 670, 684]
[930, 1088, 436, 1018, 101, 1118, 1260, 1219, 988, 1080, 1002, 241, 346, 1369, 1614, 1192, 1343, 472, 200, 338, 115, 202, 1550, 204, 650, 159, 549, 801, 685, 1040, 117, 251, 1494, 1406, 848, 403, 1435, 1190, 957, 1373, 1542]
[713, 1632, 677, 878, 195, 1607, 1567, 191, 1059, 867, 408, 722, 1367, 44, 738, 259, 968, 1293, 951, 1351, 1543, 40, 702, 423, 401, 1540, 1152, 137, 672, 1174, 1026, 1180, 414, 952, 1281, 1647, 1297, 1416, 405, 1097, 9]
[122, 1122, 315, 594, 813, 94, 1497, 153, 1628, 1216, 1157, 230, 517, 1587, 229, 1274, 561, 660, 140, 333, 20, 1574, 1213, 1155, 223, 156, 302, 844, 727, 1629, 751, 937, 303, 854, 1476, 1363, 1242, 595, 724, 1228, 1368]
[107, 924, 1425, 775, 1036, 1325, 1229, 1098, 560, 1559, 1570, 473, 383, 329, 916, 1133, 663, 516, 797, 709, 756, 873, 1515, 1620, 1404, 413, 682, 618, 1495, 625, 74, 790, 1590, 80, 370, 559, 1221, 350, 444, 421, 1654]
[1138, 239, 357, 296, 1042, 624, 759, 819, 277, 632, 1114, 1619, 343, 1014, 1426, 1004, 1649, 1598, 1410, 1333, 479, 494, 779, 589, 838, 880, 446, 13, 406, 292, 1150, 725, 1387, 2, 1385, 1384, 1509, 358, 1511, 735, 1413]
[481, 655, 981, 1310, 211, 949, 529, 340, 511, 1153, 694, 1244, 859, 236, 1061, 336, 1594, 750, 904, 1565, 1092, 1335, 72, 767, 347, 1439, 1212, 897, 507, 1239, 1288, 1158, 293, 1648, 760, 111, 565, 1091, 1125, 143, 1597]
[1378, 125, 275, 50, 1575, 344, 169, 776, 1657, 1168, 1064, 88, 1176, 889, 1096, 1296, 769, 318, 186, 531, 247, 490, 359, 136, 683, 614, 1531, 1209, 1602, 62, 990, 1038, 1669, 1417, 1600, 554, 1198, 864, 324, 1655, 641]
[1660, 755, 1427, 1084, 356, 1261, 508, 814, 371, 339, 174, 1365, 1149, 862, 1541, 581, 1191, 553, 925, 1139, 824, 812, 1638, 744, 870, 1233, 216, 915, 1599, 810, 133, 484, 1356, 1256, 816, 617, 691, 134, 1501, 1188, 620]
[1461, 1141, 322, 1673, 1022, 1016, 1052, 64, 146, 532, 41, 1447, 822, 1037, 834, 791, 1332, 1086, 1266, 102, 706, 1573, 1113, 110, 21, 203, 1032, 411, 841, 1677, 763, 535, 1252, 342, 973, 575, 773, 1486, 1592, 361, 723]
[205, 799, 1270, 1591, 1530, 373, 969, 903, 1241, 495, 271, 544, 188, 1074, 1445, 1580, 165, 1639, 504, 1276, 242, 1089, 1208, 794, 558, 1085, 1181, 802, 384, 1593, 1311, 1386, 1282, 502, 540, 869, 244, 141, 615, 1289, 1569]
[1604, 983, 1076, 536, 1603, 54, 434, 607, 1588, 1106, 400, 1087, 1184, 1451, 1320, 1472, 1222, 1611, 1474, 1130, 199, 87, 1292, 719, 1422, 363, 606, 647, 1630, 1431, 1571, 1505, 1510, 784, 70, 1235, 584, 1412, 1123, 417, 1537]
[310, 1503, 1395, 687, 1129, 588, 1525, 600, 1301, 521, 842, 47, 1108, 1502, 1521, 1079, 1338, 1609, 935, 209, 424, 861, 786, 1651, 1170, 757, 231, 1382, 1269, 644, 789, 43, 1393, 666, 402, 1506, 469, 708, 552, 1111, 1532]
[76, 85, 458, 355, 700, 1156, 592, 228, 1551, 576, 1544, 591, 1314, 79, 1407, 1124, 613, 407, 98, 1109, 32, 1450, 758, 639, 482, 1264, 1309, 448, 92, 1193, 978, 1094, 601, 999, 1273, 91, 1230, 1017, 839, 306, 354]
[294, 690, 99, 1119, 550, 985, 368, 689, 921, 372, 1469, 718, 754, 42, 265, 240, 1262, 138, 1478, 1475, 1679, 1436, 1283, 910, 929, 1556, 954, 1324, 753, 129, 1350, 1468, 382, 428, 1306, 1279, 1142, 1012, 1678, 460, 1674]

 REQUESTED COORDINATES:
3 COORDINATES at row:4, column:9
1 COORDINATES at row:13, column:4
2026 COORDINATES at row:14, column:11
2 COORDINATES at row:31, column:33
'''