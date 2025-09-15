import numpy as np

#1.Mathematical Operations
a=np.array([1,3,5,7,9])
b=np.array([10,2,4,6,8])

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

x=np.array([[7,3],[5,7]])
y=np.array([[10,9],[12,16]])
print("Matrix X:",x)
print("Matrix Y:",y)
print("X+Y:",x+y)
print("X-Y:",x-y)
print("X*Y",x*y)
y_inv=np.linalg.inv(y)
div=np.dot(x,y_inv)
print("x/y:",div)
print("Matrix multiplication:",np.dot(x,y))

#3.Random Number Generation
print("\n***Random Numbers***")

rand_arr=np.random.randint(1,21,size=5)
rand2=np.random.randint(1,21,size=(2,2))
rand3=np.random.rand(2,3)
print("Random integers (1-20):",rand_arr)
print("Random 2x2 array (1-20):",rand2)
print("Random float array:",rand3)

#4.Statistical Functions
data=np.array([2, 4, 6, 8, 10])

print("\n***Statistical Functions***")
print("Mean:",np.mean(data))
print("Median:",np.median(data))
print("Standard Deviation:",np.std(data))
print("Variance:",np.var(data))
print("Minimum:",np.min(data))
print("Maximum:",np.max(data))





