import numpy as np
print("--------ARRAY CREATION--------")
a  =  np.array([1,2,3,4,5])
b  =  np.array([5,6,7,8])
print("Array A: ",  a)
print("Array B: ",  b)

zeros = np.zeros((2,3))
ones = np.ones((2,2))
ar = np.arange(1,10)
lin = np.linspace(0,10,5)

print("Zeros:\n",zeros)
print("Ones:\n",ones)
print("Arange:",ar)
print("Linspace:",lin)

A =np.array([1,2],[3,4])
B = np.array([5,6][7,8])
print("Matrix A:\n", A)
print("Matrix B:\n", B)
print("Dot Product:\n",np.dot(A,B))
print("Transpose of A:\n",A.T)
print("Determinant of A:",np.linalg.det(A))

