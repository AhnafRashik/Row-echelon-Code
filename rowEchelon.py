import numpy as np


n = int(input("N = "))
if (n == 0):
    print("Don't waste your time Stupid !")
    return
A = np.zeros((n,n) ,dtype=float)
for i in range (n):
    rowNo = i+1
    arr_str = input(f"Row {rowNo} of [A]: ").split()
    A[i] = [int(x) for x in arr_str]

arr_str = input("[B] = ").split()

B= np.array([int(x) for x in arr_str],dtype=float)

singular = False
for i in range(n):
    #edge case
    if (A[i][i] == 0):
        #check je oi same col er kon row er sathe swap kora jay
        swapped = False
        for row in range(i + 1, n):
            if A[row][i] != 0:
                A[[i, row]] = A[[row, i]]
                B[[i, row]] = B[[row, i]]
                swapped = True
                break
        if  (not swapped):
            singular = True
            continue
    pivot = A[i][i]

    for j in range(i+1 ,n):

        # Rx = Rx - (X/pivot)*Rp
        m = (A[j][i] / pivot)
        B[j] = B[j] - m*B[i]
        A[j] = A[j] - m*A[i]


def printAugMat(A, B):
    def fmt(val):
        if abs(val) < 1e-9:  # avoid printing -0.00
            val = 0.0
        return f"{int(val)}" if val == int(val) else f"{val:.2f}"

    n = len(A)
    formatted_A = [[fmt(x) for x in row] for row in A]
    formatted_B = [fmt(x) for x in B]

    col_widths = [max(len(formatted_A[r][c]) for r in range(n)) for c in range(len(A[0]))]
    b_width = max(len(s) for s in formatted_B)

    for i in range(n):
        a_str = "  ".join(f"{formatted_A[i][c]:>{col_widths[c]}}" for c in range(len(A[0])))
        b_str = f"{formatted_B[i]:>{b_width}}"
        print(f"{a_str} │ {b_str}")

printAugMat(A,B)
