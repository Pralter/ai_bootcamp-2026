A = [[0, 0], [0, 0]]
B = [[0, 0], [0, 0]]
C = [[0, 0], [0, 0]]


print("Enter the first matrix:")
for i in range(2):
    for j in range(2):
        A[i][j] = int(input(f"A[{i}][{j}]: "))


print("\nEnter the second matrix:")
for i in range(2):
    for j in range(2):
        B[i][j] = int(input(f"B[{i}][{j}]: "))

for i in range(2):
    for j in range(2):
        C[i][j] = 0
        for k in range(2):
            C[i][j] += A[i][k] * B[k][j]


print("\nResult:")
for row in C:
    print(row)
