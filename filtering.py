import numpy as np

'''
    Filtering : Used to select elements that match a particular 
    condition from an array
'''

array1 = np.array([1,2,3,4,5,6,7,8,9,10])

sample1 = array1[array1>5]#Selects all elements above 5
sample2 = array1[array1<5]#Selects all elements below 5
sample3_evens = array1[array1%2 == 0]#Selects all elements which is divisible by 2 or even

print(sample1)
print(sample2)
print(sample3_evens)

#----------------------------------------------------------------------------------------------


'''
    np.where() allows us to select particular elements on a condition
    and fill them with placeholder values
'''

print(np.where(array1<5,array1,0))