import numpy as np

#1.Mathematical Operations
a=np.array([1,2,3,4,5])
b=np.array([6,7,8,9,10])

print("Array a:",a)
print("Array b:",b)

print("\n***Mathematical Operations***")
print("Addition:",a+b)
print("Subtraction:",a-b)
print("Multiplication:",a*b)
print("Division:",a/b)
print("Power:",a**2)

#2.Linear Algebra
print("\n***Linear Algebra***")
matrix1=np.array([[1,2], [3,4]])
matrix2=np.array([[5,6],[7,8]])

print("Matrix 1:\n",matrix1)
print("Matrix 2:\n",matrix2)

print("Matrix Multiplication:\n",np.dot(matrix1,matrix2))
print("Determinant of Matrix1:",np.linalg.det(matrix1))
print("Inverse of Matrix1:\n",np.linalg.inv(matrix1))
print("Eigenvalues of Matrix1:",np.linalg.eig(matrix1)[0])
print("Eigenvectors of Matrix1:\n",np.linalg.eig(matrix1)[1])

#3.Random Number Generation
print("\n***Random Numbers***")
print("Random Integers (0-10):",np.random.randint(0,10,size=5))
print("Random Floats (0-1):",np.random.rand(5))
print("Normal Distribution (mean=0, std=1):",np.random.randn(5))

#4.Statistical Functions
data=np.array([2, 4, 6, 8, 10])

print("\n***Statistical Functions***")
print("Mean:",np.mean(data))
print("Median:",np.median(data))
print("Standard Deviation:",np.std(data))
print("Variance:",np.var(data))
print("Minimum:",np.min(data))
print("Maximum:",np.max(data))
