PIECE_SIZES = []
FLAG = 0

with open("data.txt", "r") as f :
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
        pieces_needed = d[1].split(" ")[1:]
        total_piece_size = 0
        for p in range(len(pieces_needed)):
            total_piece_size += int(pieces_needed[p]) * PIECE_SIZES[p]

        if total_piece_size > board_size:
            continue
        elif total_piece_size * 1.2< board_size:
            FLAG += 1
        else:
            print("DUBIOUS CASE")
            print(f"PIECES_NEEDED {pieces_needed}")
            print(f"piece sizes {PIECE_SIZES}")
            print(f"total_piece_size {total_piece_size}")
            print(f"board_size {board_size}")
            input()

print(FLAG)
