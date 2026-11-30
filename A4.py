def to_coordinate(pos: str):
    return ("abcdefgh".find(pos[0]) + 1, int(pos[1]))

def reachable_positions_from(coordinate: tuple):
    reachable_positions = []
    valid_reachable_positions = []
    pos_x, pos_y = coordinate

    # 2 to left
    reachable_positions.extend([(pos_x+2,pos_y+1), (pos_x+2,pos_y-1)])
    # 2 to right
    reachable_positions.extend([(pos_x-2,pos_y+1), (pos_x-2,pos_y-1)])
    # 2 up
    reachable_positions.extend([(pos_x+1,pos_y+2), (pos_x-1,pos_y+2)])
    # 2 down
    reachable_positions.extend([(pos_x+1,pos_y-2), (pos_x-1,pos_y-2)])

    for pos in reachable_positions:
        pos_x, pos_y = pos
        if 0 < pos_x < 9 and 0 < pos_y < 9:
            valid_reachable_positions.append(pos)

    return valid_reachable_positions

start_pos = to_coordinate(input())
end_pos = to_coordinate(input())
pos_to_check = [start_pos]

steps_from_start = 0
while pos_to_check.__len__() > 0:
    pos_to_check_next_cycle = []
    for pos in pos_to_check:
        if pos == end_pos:
            print(steps_from_start)
            pos_to_check_next_cycle = []
            break
        pos_to_check_next_cycle.extend(reachable_positions_from(pos))

    steps_from_start += 1
    pos_to_check = pos_to_check_next_cycle