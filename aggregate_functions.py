import numpy as np

'''
    Aggregate Functions: Functions that act on a group of values
'''

array1 = np.array([1,2,3,4,5,6,7,8,9,10])

'''
Some Basic Aggregate Functions
'''

print(array1.sum())#Sum of all elements
print(array1.mean())#Mean of array
print(array1.std())#Standard deviation of the array
print(array1.var())#Variance of the array
print(array1.min())#Minimum element in the array
print(array1.max())#Max element in the array
print(array1.argmin())#Gives the index of the minimum element

#----------------------------------------------------------------------------------------------------------

'''
    Use of Sum on 2D Arrays using axis parameter
    Axis  = 1 : adds all individual rows
    Axis  = 0 : adds all individual columns
'''

array2 = np.array([[1,2,3,4,5,6,7,8,9,10],[2,4,6,8,10,12,14,16,18,20]])


print(np.sum(array2,axis = 0))


