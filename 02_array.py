import numpy as np

ar_id = np.array([10,20,30,40])
print(ar_id)


#2d array
arary_2d = np.array([[1,2,3],
                    [4,5,6],
                    [7,8,9]])

print(arary_2d)

#multi dimesional array


#matrix
matrix = np.array([[1,2,3]
                   ,[4,5,6]])
print(matrix)



#converting py array into numpy array
arr = [1,2,3,4,]

numpy=np.array(arr)
print(arr)

#array with 0 default value-> numpy provide zeros function for that used for future values

#np.zeros(shape) shape=length

zeros_arr = np.zeros(3)
print(zeros_arr)


#array with one default value-> numpy provide zeros function for that used for future values
#np.ones(shape) shape=length
ones_arr = np.ones((2,3))
print(ones_arr)


#array with any default values-> numpy provide full function for that used for future values
#np.full((shape), number)       shape=length

filled_arr = np.full((2,3),7)
print(filled_arr)



#crearing sequences of numbers in num py it is like range function of python but it returns numpy array
#arrage(start, stop, step)

arr=np.arange(1,10,2)
print(arr)


#creating identity matrix
# eye(size)
identity_matrix = np.eye(4)
print(identity_matrix)