import numpy as np

# --- Array Creation ---
arr1d = np.array([1, 2, 3])
arr2d = np.array([[1, 2], [3, 4]])

print("1D array:", arr1d)
print("2D matrix:\n", arr2d)

# --- Indexing & Updating ---
print('A(1,2) = ', arr2d[0, 1])
arr2d[1, 1] = 10
print("Updated 2D matrix:\n", arr2d)

# --- Slicing ---
print("First row:", arr2d[0, :])
print("Second column:", arr2d[:, 1])

# --- Type, Shape, Size ---
print("type of arr1d:", type(arr1d))
print("type of arr2d:", type(arr2d))

print("Shape of arr1d:", arr1d.shape)
print("Shape of arr2d:", arr2d.shape)

print("Size of arr1d:", arr1d.size)
print("Size of arr2d:", arr2d.size)

# --- Vectors and Matrices ---
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Matrix A:\n", A)
print("Matrix B:\n", B)

# Element-wise addition
print("A + B:\n", A + B)

# Element-wise multiplication
print("A * B:\n", A * B)

# Dot product (matrix multiplication)
print("A dot B:\n", np.dot(A, B))

# Transpose
print("Transpose of A:\n", A.T)

# --- Array Creation Utilities ---
zeros = np.zeros((2, 3))
ones = np.ones((3, 3))
identity = np.eye(3)
arange_arr = np.arange(0, 10, 2)
linspace_arr = np.linspace(0, 1, 5)

print("Zeros:\n", zeros)
print("Ones:\n", ones)
print("Identity:\n", identity)
print("Arange:\n", arange_arr)
print("Linspace:\n", linspace_arr)

# --- Reshape & Flatten ---
reshaped = np.arange(6).reshape(2, 3)
flattened = reshaped.flatten()

print("Reshaped:\n", reshaped)
print("Flattened:", flattened)

# --- Boolean Masking ---
arr = np.array([10, 20, 30, 40, 50])
print("Values > 25:", arr[arr > 25])

# --- Broadcasting Example ---
x = np.array([[1], [2], [3]])
y = np.array([10, 20, 30])
print("Broadcasted addition:\n", x + y)

# --- Aggregation Functions ---
data = np.array([[1, 2], [3, 4]])
print("Sum:", data.sum())
print("Mean:", data.mean())
print("Max:", data.max())
print("Min:", data.min())
print("Standard Deviation:", data.std())
print("Sum along columns:", data.sum(axis=0))
print("Sum along rows:", data.sum(axis=1))
