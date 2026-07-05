import numpy as np
arr = np.array([10,20,30,40,50])


#                                           property of numpy array



# print(arr.ndim) to find the dimension of the array
# print(arr.shape) to find the shape of the array row column
# print(arr.size) to find the total number of elements in the arr
# print(arr.dtype) # to find the data type of the array
# print(arr.itemsize) # to find the size of each element in the array
# print(arr.nbytes) # to find the total number of bytes consumed by the array
# print(arr[1:5]) use to find subpart of the array


#                                           statics propertty of numpy array


# print(arr.sum())print(arr.sum())
# print(arr.reshape(5, 1)) # to change the shape of the array
# print(arr.flatten()) # to convert the array into 1D array
# print(np.where(arr>20)) # to find the index of the elements which are greater than 20
# print(np.unique(arr)) # to find the unique elements in the array
# print(np.sort(arr)) # to sort the array in ascending order
# print(arr.std(axis=0)) # to find the sum of the array along the axis 0
# print(arr.std(axis=1)) # to find the sum of the array along the axis 1
# print(np.argmax(arr)) # to find the index of the maximum element in the array
# # print(np.argmin(arr)) # to find the index of the minimum element in the array
# print(np.concatenate([a+ b])) # to concatenate two arrays

# print(arr[arr>23]) # to find the index of the elements which are greater than 34
print(arr+5)