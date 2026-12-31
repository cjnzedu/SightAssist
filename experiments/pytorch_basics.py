import torch
import numpy as np

x_scalar = torch.tensor(5)
x_vector = torch.tensor([1, 2, 3])

x_matrix = torch.tensor([[1, 2, 3], [4, 5, 6]])
x_tensor3d = torch.tensor([[[0, 0, 0], [1, 1, 1]], [[2, 2, 2], [3, 3, 3]], [[4, 4, 4], [5, 5, 5]]])

# print(x_matrix2.shape, x_matrix2.ndim, x_matrix2.dtype)
# print(x_matrix.shape, x_matrix.ndim, x_matrix.dtype)
# print(x_vector.shape, x_vector.ndim, x_vector.dtype)
# print(x_scalar.shape, x_scalar.ndim, x_scalar.dtype)

# data = [[1, 2, 3],[3, 4, 5]]
# np_arr = np.array(data)
# x_np = torch.tensor(np_arr)
# print(x_np.shape, x_np.dtype)
# np_arr[0, 0] = 99
# print(x)

index = x_matrix[1, 1]
print(index)
column2 = x_matrix[:, 1]
print(column2)
reshaped_matrix = x_matrix.reshape(3, 2)
print(reshaped_matrix)
permuted_matrix = x_tensor3d.permute(1, 0, 2)

tensorA = torch.tensor([[1, 2], [3, 4]])
tensorB = torch.tensor([[11, 12], [13, 14]])
res = torch.mul(tensorA, tensorB)
print(res)

res2 = torch.matmul(tensorA, tensorB)
print(res2)
