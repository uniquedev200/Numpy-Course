import numpy as np

'''
    Generation of Random Numbers using Numpy library
'''

rng = np.random.default_rng()#Random number generator function

print(rng.integers(low = 1, high = 100))#.integers generates random number from low to high parameter
print(rng.integers(low = 1, high = 100,size = (2,2)))#size allows you to assign shape for an array which will be filled with random numbers
print(np.random.uniform(low = 1,high = 100,size = (2,2)))#Gives random floating point numbers between 0 to 1
np.random.seed(seed = 1)#Sets seed value such that all repeated calls with same param produces same output  

'''
    Using random to work with arrays
'''

array1 = np.array([1,2,3,4,5,6,7,8,9,10])

rng.shuffle(array1) #Shuffles the array around
print(array1)
print(rng.choice(array1,size = (3,3))) #Selects random elements from array to fill array of specified size
