# def sum_matrix(matrix1, matrix2):
#     result = [[matrix1[i][j] + matrix2[i][j] for j in range(len(matrix1[0]))] for i in range(len(matrix1))]
#     return result
# def subtract_matrix(matrix1, matrix2):
#     result = [[matrix1[i][j] - matrix2[i][j] for j in range(len(matrix1[0]))] for i in range(len(matrix1))]
#     return result
# def multiply_matrix(matrix1, matrix2):
#     result = [[sum(matrix1[i][k] * matrix2[k][j] for k in range(len(matrix1[0]))) for j in range(len(matrix2[0]))] for i in range(len(matrix1))]
#     return result
# def transpose_matrix(matrix):
#     result = [[matrix[j][i] for j in range(len(matrix))] for i in range(len(matrix[0]))]
#     return result
# def print_matrix(matrix):
#     for row in matrix:
#         print(row)
# # Example usage
# matrix1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# matrix2 = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]
# print("Matrix 1:")
# print_matrix(matrix1)
# print("\nMatrix 2:")
# print_matrix(matrix2)
# sum_result = sum_matrix(matrix1, matrix2)
# print("\nSum of matrices:")
# print_matrix(sum_result)
# subtract_result = subtract_matrix(matrix1, matrix2)
# print("\nSubtraction of matrices:")
# print_matrix(subtract_result)
# multiply_result = multiply_matrix(matrix1, matrix2)
# print("\nMultiplication of matrices:")
# print_matrix(multiply_result)
# transpose_matrix1 = transpose_matrix(matrix1)
# print("\nTranspose of matrix 1:")
# print_matrix(transpose_matrix1)
# transpose_matrix2 = transpose_matrix(matrix2)
# print("\nTranspose of matrix 2:")
# print_matrix(transpose_matrix2)
# import numpy as np
# n=int(input("Enrer size: "))
# x=np.array(n)
# for i in range(0,n):
#   x[i]=int(input("Enter element: "))
# print(x)
# print(x.reshape(2,2))
    
# import numpy as np
# n=int(input("Enter size: "))
# x=np.zeros((n,n),dtype=int)
# for i in range(n):
#     for j in range(n):
#         x[i][j]=int(input("Enter element: "))
# print(x)


# import numpy as np
# import math
# n=int(input("Enrer size: "))
# x = list(map(int, input().split()))
# print(np.array(x).reshape(int(math.sqrt(n)),int(math.sqrt(n))))



import numpy as np

R = int(input("Enter the number of rows:"))
C = int(input("Enter the number of columns:"))

x = list(map(int, input().split()))

# For printing the matrix
matrix = np.array(x).reshape(R, C)
print(matrix)