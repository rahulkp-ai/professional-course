import numpy as np

array = np.ones((4,))
print(array)
print(array.shape)

expanded = array[np.newaxis, :]
print(expanded.shape)

array = np.array([[3,12,11],[45,22,11],[56,15,22]])
print(array<20)

print(array[array<20])

a = np.arange(6)
print(a)
print(a[1:4])

first = np.full((2,12),2)
second = np.full((2,7),2)
print(first)
print(second)
horizondal_stack = np.hstack((first,second))
print(horizondal_stack)

first = np.full((3,3),1)
second = np.full((3,3),2)
print(first)
print(second)
vertical_stack = np.vstack((first,second))
print(vertical_stack)

array = np.arange(1,11)
print(array)
print(np.hsplit(array,2))
first,second = np.hsplit(array,2)
print(first)
print(second)