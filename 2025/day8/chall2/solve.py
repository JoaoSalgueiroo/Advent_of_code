def calculate_distance(v, q):
    distance = (v[0]- q[0])**2 + (v[1] - q[1])**2 + (v[2] - q[2]) ** 2
    return [distance, v, q]

def connect(dists):
    circuits = []
    count = 0
    for distance, first, second in dists:
        f_circuit = None
        s_circuit = None

        for i in range(len(circuits)):
            if first in circuits[i]:
                f_circuit = i
            if second in circuits[i]:
                s_circuit = i

        if f_circuit is not None and s_circuit is not None:
            if f_circuit == s_circuit:
                continue
            else:
                circuits[f_circuit].extend(circuits[s_circuit])
                count +=1 
                circuits[s_circuit]=[]
        elif f_circuit is not None:
            circuits[f_circuit].append(second)
            count +=1
        elif s_circuit is not None:
            circuits[s_circuit].append(first)
            count+=1
        else:
            circuits.append([first, second])
            count+=1
        if count == 999:
            print("FLAG", first[0]* second[0])
            return
    return sorted([len(circuit) for circuit in circuits], reverse=True)

def main():
    with open("data.txt", "r") as f:
        contents = f.readlines()
    
    position_v = []
    for line in contents:
        arr = [int(v) for v in line.split(",")]
        position_v.append(arr)
    
    dists = []
    for i in range(len(position_v)):
        for j in range(i+1, len(position_v)):
            dists.append(calculate_distance(position_v[i], position_v[j]))

    dists.sort(key=lambda x: x[0])

    circuit_sizes = connect(dists)

if __name__ == "__main__":
    main()
