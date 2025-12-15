def calculate_area(p, q):
    return abs((p[0] - q[0])+1) * abs((p[1] - q[1])+1)

def main():
    with open("data.txt", "r") as f:
        contents = f.readlines()
    cords_a = []
    for line in contents:
        cords_a.append([int(v) for v in line.split(",")])
    biggest_area = 0
    for i in range(len(cords_a)):
        for j in range(i+1, len(cords_a)-1):
            area = calculate_area(cords_a[i],cords_a[j])
            if area > biggest_area:
                biggest_area = area
    print(biggest_area)



if __name__ == "__main__":
    main()
