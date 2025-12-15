with open("data.txt", "r") as f:
    contents = f.readlines()

FLAG = 0
init_pos = contents[0].find("S")

active_beams = [init_pos]
i = 0
for line in contents[1:]:
    i+= 1
    to_add = []
    removed = []
    for beam in active_beams:
        if line[beam] == "^":
            removed.append(beam)
            to_add.append(beam+1)
            to_add.append(beam-1)
            FLAG += 1
    for beam in to_add:
        if beam not in active_beams:
            active_beams.append(beam)
    for beam in removed:
        active_beams.remove(beam)

print("FINAL FLAG:" , FLAG)
