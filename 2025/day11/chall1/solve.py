def traverse(chart, init, num):
    if init == "out":
        return True
    total_paths = 0
    for next_device in chart.get(init, []):
        total_paths += traverse(chart, next_device, num)
    return total_paths

def main():
    chart = {}
    with open("data.txt", "r") as f:
        for line in f:
            line = line.strip()
            if line:
                key, values_l = line.split(":")
                values = values_l.split()
                chart[key.strip()] = values
    
    result = traverse(chart, "you", 0)
    print(result)

if __name__ == "__main__":
    main()
