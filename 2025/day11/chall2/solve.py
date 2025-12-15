def count_paths_memo(chart):
    mem = {}
    def dfs(node, fft_found=False, dac_found=False):
        key = (node, fft_found, dac_found)
        if key in mem:
            return mem[key]
        if node == "fft":
            fft_found = True
        if node == "dac":
            dac_found = True
        if node == "out":
            mem[key] = (fft_found and dac_found)
            return mem[key]

        total = 0
        for n in chart.get(node, []):
            total += dfs(n, fft_found, dac_found)
        mem[key] = total
        return total
    
    return dfs("svr")


def main():
    chart = {}
    with open("data.txt", "r") as f:
        for line in f:
            line = line.strip()
            if line:
                key, values_l = line.split(":")
                values = values_l.split()
                chart[key.strip()] = values
    
    result = count_paths_memo(chart)
    print(result)

if __name__ == "__main__":
    main()
