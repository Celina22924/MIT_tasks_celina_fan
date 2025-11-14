import random

GRID_SIZE = 10
NUM_PEOPLE = 3
NUM_ANIMALS = 5

def set_up():
    forest = [[" " for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
    forest[0][0] = "R"
    for i in range(NUM_PEOPLE):
        x, y = random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1)
        while forest[x][y] != " ":
            x, y = random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1)
        forest[x][y] = "P"
    for i in range(NUM_ANIMALS):
        x, y = random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1)
        while forest[x][y] != " ":
            x, y = random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1)
        forest[x][y] = "A"
    return forest


def scan_for(forest, R_row, R_col, target):
    found = []
    end_row = len(forest)
    end_col = len(forest[0])
    rows = R_row - 2, R_row - 1, R_row, R_row + 1, R_row + 2
    cols = R_col - 2, R_col - 1, R_col, R_col + 1, R_col + 2
    for row in rows:
        if 0 <= row < end_row:
            for col in cols:
                if end_col > col >= 0:
                    if forest[row][col] == target:
                        found.append((row,col))
    return found


def move_R(forest, R_row, R_col):
    forest[R_row][R_col] = " "
    if R_col == 7 and R_row != 2:
        R_row -= 1
    elif R_col == 2 and R_row != 7:
        R_row += 1
    elif R_row == 7 and R_col != 7:
        R_col += 1
    elif R_row < 2:
        R_col += 1
    forest[R_row][R_col] = "R"
    return forest, R_row, R_col

def final_report(status,move,found_animal,found_people,battery):
    print()
    print("=== SEARCH COMPLETE ===")
    print('Total moves:', move)
    print('People found:', str(found_people) + "/" + str(NUM_PEOPLE))
    print('Animals found:', str(found_animal) + "/" + str(NUM_ANIMALS))
    print('Final battery:', str(battery) + "%")
    print("Status:", status)

def main():
    forest = set_up()
    R_row, R_col = 0, 0
    battery = 100
    finish = False
    move = 0
    found_animal = 0
    found_people = 0
    status = ""

    print('=== FOREST SEARCH ROBOT ===\n')
    print('Starting search at position (0,0)')
    print('Battery:', str(battery) + "%")

    while not finish:
        move += 1
        forest, R_row, R_col = move_R(forest, R_row, R_col)
        people_locations = scan_for(forest, R_row, R_col, "P")
        animal_locations = scan_for(forest, R_row, R_col, "A")
        battery -= 5
        print()
        print('Move', str(move) + ": Position (" + str(R_row) + ", " + str(R_col) + ")")
        print("Scanning area...")

        if people_locations:
            for px,py in people_locations:
                print("Found: Person at (" + str(px) + ", " + str(py) + ")")
                forest[px][py] = " "
                found_people += 1
        if animal_locations:
            for ax,ay in animal_locations:
                print("Found: Animal at (" + str(ax) + ", " + str(ay) + ")")
                forest[ax][ay] = " "
                found_animal += 1
        print('Battery:', str(battery) + "%")

        if found_animal == NUM_ANIMALS and found_people == NUM_PEOPLE:
            finish = True
            status = "All targets located"
        elif battery == 0:
            finish = True
            missing = (NUM_ANIMALS - found_animal) + (NUM_PEOPLE - found_people)
            status = f"Missing {missing} targets"

    final_report(status,move,found_animal,found_people,battery)

if __name__ == "__main__":
    main()
