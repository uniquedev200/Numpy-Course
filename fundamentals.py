import numpy as np

'''
Numpy arrays that support mathematical operations that 
standard arrays dont
'''
array  = np.array([[1.1,2.0,3.1],[4.0,5.2,6.3]])
array *=1 #For example standard arrays dont support multiplication
print(array.ndim) #Gets the dimension of the array return non homogenous if inconsistent
print(array.shape) #Gets the amount of elements at different levels of the array(outer to inner) , For example here:(2,3)
print(array[0 , 1]) #Numpy supports chain indexing in its arrays
print(array[:,0])#Selecting elements in coloums  of multiple rows using slicing and chain indexing
#-----------------------------------------------------------------
'''
Vectorized Math Functions

Numpy gives math functions that are built to work with vectors
'''
print(np.sqrt(array))#Square root function
print(np.round(array))#Rounds down all elements
print(np.ceil(array))#Rounds up all elements
print(np.pi)#Returns pi value up to 15 decimal digits

'''
Exercise given a vector comprised of radii of different circles, calculate areas of circles
'''

radii = np.array([1,2,3])
area = radii * np.pi * 2
print(area)

'''
Vector Arithematic using Numpy
'''

array1 = np.array([1,2,3])
array2 = np.array([4,5,6])

print(array1+array2)#Adds corresponding elements
print(array1-array2)#Subracts corresponding elements
print(array1*array2)#Multiplies corresponding elements
print(array1/array2)#Divides corresponding elements
print(array1**array2)#Rasies elements to the powers of the corresponding elements   