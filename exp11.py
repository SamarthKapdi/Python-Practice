print('Samarth Kapdi, 0863CS231141')  

# Input dimensions
r1 = int(input('Enter rows of first matrix: '))  
c1 = int(input('Enter columns of first matrix: '))  
r2 = int(input('Enter rows of second matrix: '))  
c2 = int(input('Enter columns of second matrix: '))  

if c1 != r2:
    print('Matrix multiplication not possible!')  
else:
    print('Enter elements of first matrix:')
    mat1 = []
    for i in range(r1):
        row = [float(x) for x in input().split()]
        mat1.append(row)
    print('Enter elements of second matrix:')
    mat2 = []
    for i in range(r2):
        row = [float(x) for x in input().split()]
        mat2.append(row)
    # Multiply matrices
    result = [[0 for _ in range(c2)] for _ in range(r1)]
    for i in range(r1):
        for j in range(c2):
            for k in range(c1):
                result[i][j] += mat1[i][k] * mat2[k][j]  # Multiply and add
    print('Resultant matrix:')
    for row in result:
        print(row)  # Output