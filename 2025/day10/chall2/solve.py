from scipy.optimize import milp, LinearConstraint, Bounds

FLAG = 0
with open('reformated_data.txt', 'r') as file:
    # MATRIX CREATION
    for line in file:
        b = []

        elements = line.split()
        h = 0
        l = 0
        row_idx = 0
        for elem in elements:
            if elem.startswith("(") and elem.endswith(")"):
                l += 1

        for elem in elements:
            if elem.startswith('{') and elem.endswith('}'):
                for i in elem.split(","):
                    i = i.replace("{","").replace("}","")
                    b.append(int(i))
                    h+=1
                A = [[0 for _ in range(l)] for _ in range(h)]
            elif elem.startswith('(') and elem.endswith(')'):
                nums = elem[1:-1].split(",")
                for n in nums:
                    A[int(n)][row_idx] = 1
                row_idx += 1

        #Integer linear programming
        num_vars = len(A[0])
        c = [1] * num_vars                                                                  # All coeficients are one
        constraints = LinearConstraint(A, lb=b, ub=b)                                       # x0 + x1 + ... xn = b[i]
        bounds = Bounds(lb=[0]*num_vars)                                                    # Must be above 0
        integrality = [1] * num_vars                                                        # 1 is integer, 0 is non-discrete variable
        result = milp(c=c, constraints=constraints, bounds=bounds, integrality=integrality) # Compute the minimum value
        FLAG+= int(result.fun)

print(FLAG)
