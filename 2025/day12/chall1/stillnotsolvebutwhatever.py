PIECE_SIZES = []
FLAG = 0

with open("datatest.txt", "r") as f :
    data = f.read().split("\n\n")
    pieces = data[:-1]
    cases = data[-1]
    for p in pieces:
        size = 0
        for s in p:
            if s == "#":
                size += 1
        PIECE_SIZES.append(size)
    for case in cases.splitlines():
        d = case.split(":")
        board_size = int(d[0].split("x")[0]) * int(d[0].split("x")[-1])
        board_size_cords = [(d[0].split("x")[0]), int(d[0].split("x")[-1])]
        squares_num = int(d[0].split("x")[0])//3 * int(d[0].split("x")[-1])//3
        pieces_needed = sum(int(x) for x in d[1].split(" ")[1:])
        pieces_needed_l = d[1].split(" ")[1:]
        total_piece_size = 0
        for p in range(len(pieces_needed_l)):
            total_piece_size += int(pieces_needed_l[p]) * PIECE_SIZES[p]
        if total_piece_size > board_size:
            continue
        if pieces_needed <= squares_num:
            FLAG += 1
        else:
            print("DUBIOUS CASE")
            print(f"pieces_needed {pieces_needed}")
            print(f"squares_num {squares_num}")
            print(f"board_size {board_size}")
            print(f"board_size_cords {board_size_cords}")
            print(f"total_piece_size {total_piece_size}")
            input()

print(FLAG)
