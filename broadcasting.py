import numpy as np

'''
    Broadcasting: Allows array of different shapes to be used for arithematic by virtually
    expanding their dimensions
'''


'''
    Rules:
    1. Corresponding dimensions should match 
    or
    2. Corresponding dimension pair should have 1 as one of the elements
'''


array1 = np.array([[1,2,3,4,5,6,7,8,9,10]])
array2 = np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])

#Valid Dimensions Example:- (1,10),(10,1)
print(array1.shape)
print(array2.shape)

#Broadcasting
print(array1*array2)
#----------------------------------------------------------------------------
array3 = np.array([[1,2,3,4,5,6,7,8,9,10],[2,4,6,8,10,12,14,16,18,20]])
array4 = np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])

#Invalid Dimensions Example:- (2,10) , (10,1) [Corresponding first dimensions pair doesnt have matching numbers or 1]
print(array3.shape)
print(array4.shape)

#Broadcasting throws an error
print(array3*array4)



