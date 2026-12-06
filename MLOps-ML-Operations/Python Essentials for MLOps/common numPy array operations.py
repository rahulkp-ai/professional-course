import numpy as np

array = np.array([140,174,166,192])
print(array)
print(array/2.2)

array = np.ones((3,4))
print(array)

print(array.reshape((4,3)))

arr = np.arange(0,100,5)
print(arr.reshape((4,5)))

print(arr.flatten())