import numpy as np
#numpy arr prop with mathematical operations

#how to check shape, size and type of an array
# to perform any operations we need to find number of dimensions we need to haev proper know how of that array


#shape: used to find out shape of any error used with working with multi dimensional data like how is it struc, dimensions
# arr_2d = np.array([[1,2,3],
#                    [4,5,6]])
# print(arr_2d.shape)



#size: ttl number of size in an array
# arr_2d = np.array([[1,2,3],
#                    [4,5,6]])
# print(arr_2d.size)


#ndmin: to find out number of dimensions
arr_1d = np.array([1,2,3])
arr_2d = np.array([[1,2,3],
                   [4,5,6]])
arr_multi = np.array([[[1,2], [4,5], [7,8], [11,12]]])

print(arr_1d.ndim) #1
print(arr_2d.ndim) #2
print(arr_multi.ndim) #3


#dtype: return the data type of element in array
arr_1d = np.array([1.0,2,3])
print(arr_1d.dtype)


#astype: to change data type of an array
#astype(newtype)
arr=np.array([1.0, 2.5, 3.6])

print(arr)
int_arr= arr.astype(int)
print(int_arr)