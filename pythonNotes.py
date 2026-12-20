# ============================================================
# 1. IMPORTING LIBRARIES
# ============================================================

# Libraries are collections of tools other people have written.
# NumPy is used for arrays, matrices and mathematical operations.
# We write "np" as a shorter name for numpy.

import numpy as np
import matplotlib.pyplot as plt
import pickle


# ============================================================
# 2. CREATING ARRAYS
# ============================================================

# A 1D array is basically a list of numbers.
a = np.array([1, 2, 3, 4])

# A 2D array is a matrix (rows and columns).
A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

# Check the dimensions of an array.
print(A.shape)       # (2, 3) means 2 rows and 3 columns

# Check how many dimensions it has.
print(A.ndim)        # 2


# ============================================================
# 3. INDEXING – ACCESSING ELEMENTS
# ============================================================

# VERY IMPORTANT:
# Python starts counting at ZERO, not ONE!

x = np.array([10, 20, 30, 40, 50])

print(x[0])          # 10 (first element)
print(x[1])          # 20 (second element)
print(x[-1])         # 50 (last element)

# SLICING:
# The first number is where we START.
# The second number is where we STOP.
# Python does NOT include the stopping index!

print(x[:2])         # [10, 20] (first two elements)
print(x[2:])         # [30, 40, 50] (from index 2 onwards)
print(x[1:4])        # [20, 30, 40] (index 1, 2, 3)

# Remember:
# x[:3] gives 3 elements, NOT 4.


# ============================================================
# 4. SELECTING ROWS AND COLUMNS IN MATRICES
# ============================================================

A = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

# General format:
# A[rows, columns]

print(A[0, :])       # First row: [1, 2, 3]
print(A[:, 0])       # First column: [1, 4, 7]

print(A[1, :])       # Second row
print(A[:, 1])       # Second column

print(A[:2, :])      # First TWO rows, all columns
print(A[:, :2])      # All rows, first TWO columns

print(A[:2, :2])     # First TWO rows AND first TWO columns

# This is a common quiz mistake:
# A[:2, :2] works because A is a 2D array.
# If a is only 1D, a[:2, :2] gives an error.
# A 1D array only has ONE indexing dimension!


# ============================================================
# 5. CREATING ARRAYS WITH NUMPY FUNCTIONS
# ============================================================

# Create an array filled with zeros.
zeros = np.zeros((2, 3))
# Result: 2 rows and 3 columns of zeros.

# Create an array filled with ones.
ones = np.ones((2, 3))

# Create a 4x1 column of fives.
fives = np.ones((4, 1)) * 5

# Identity matrix (ones on diagonal, zeros elsewhere).
identity = np.eye(3)

# Create numbers from 0 up to (but NOT including) 5.
numbers = np.arange(0, 5)
# Result: [0, 1, 2, 3, 4]

# Create evenly spaced numbers.
evenly_spaced = np.linspace(0, 10, 5)
# Result: [0, 2.5, 5, 7.5, 10]

# Generate 100 random numbers between 0 and 1.
random_numbers = np.random.rand(100)


# ============================================================
# 6. MATHEMATICAL OPERATIONS
# ============================================================

A = np.array([1, 2, 3])
B = np.array([4, 5, 6])

# Addition.
print(A + B)         # [5, 7, 9]

# Subtraction.
print(A - B)         # [-3, -3, -3]

# Element-wise multiplication.
print(A * B)         # [4, 10, 18]

# Element-wise division.
print(B / A)

# Powers.
print(A ** 2)        # [1, 4, 9]

# IMPORTANT DIFFERENCE:
# In NumPy:
# *  means element-wise multiplication.
# @  means matrix multiplication.
# ** means power.
#
# In MATLAB:
# .* means element-wise multiplication.
# *  means matrix multiplication.
# .^ means element-wise power.

# Matrix multiplication example.
print(A @ B)         # 32 (dot product)


# ============================================================
# 7. TRANSPOSE – SWITCHING ROWS AND COLUMNS
# ============================================================

A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

# .T switches rows and columns.
print(A.T)

# Original:
# [[1, 2, 3],
#  [4, 5, 6]]
#
# Transposed:
# [[1, 4],
#  [2, 5],
#  [3, 6]]


# ============================================================
# 8. BOOLEAN CONDITIONS AND COMPARISONS
# ============================================================

x = np.array([1, 5, 8, 2, 9])

# Comparison operators:
# ==  equal to
# !=  not equal to
# >   greater than
# <   less than
# >=  greater than or equal to
# <=  less than or equal to

print(x > 5)
# [False, False, True, False, True]

# Select only the values greater than 5.
print(x[x > 5])
# [8, 9]

# Change all values greater than 5 to 1.
x[x > 5] = 1
print(x)
# [1, 5, 1, 2, 1]

# Remember this pattern:
# array[condition] = new_value


# ============================================================
# 9. FINDING INDICES
# ============================================================

x = np.array([2, 5, 8, 3, 9])

# Find the INDEX positions where values are greater than 5.
indices = np.where(x > 5)[0]

print(indices)
# [2, 4]

# Get the first three matching indices.
first_three = np.where(x > 1)[0][:3]

# IMPORTANT:
# x > 5 gives True/False values.
# np.where(x > 5)[0] gives the actual index positions.


# ============================================================
# 10. IF / ELSE STATEMENTS
# ============================================================

x = 5

if x > 3:
    print("x is greater than 3")
else:
    print("x is not greater than 3")

# Python uses indentation to show which commands belong
# inside the if or else statement.


# ============================================================
# 11. FOR LOOPS
# ============================================================

# A for loop repeats something a specific number of times.

for i in range(5):
    print(i)

# Output:
# 0
# 1
# 2
# 3
# 4

# Remember:
# range(5) starts at 0 and stops BEFORE 5.


# ============================================================
# 12. WHILE LOOPS
# ============================================================

# A while loop keeps running as long as its condition is True.

x = 1

while x > 0.1:
    x = x / 2

print(x)

# This repeatedly divides x by 2 until it becomes <= 0.1.
# Make sure the loop condition can eventually become False!


# ============================================================
# 13. FUNCTIONS
# ============================================================

# A function is reusable code that performs a task.

def square(x):
    return x ** 2

print(square(5))     # 25

# def creates the function.
# return sends the answer back.


# ============================================================
# 14. DICTIONARIES
# ============================================================

# A dictionary stores information as key-value pairs.

data = {
    'a': 3,
    'b': 5,
    'c': 9
}

# Get the value associated with a key.
print(data['b'])     # 5

# Change the value associated with a key.
data['b'] = 100

# Add a new key-value pair.
data['d'] = 20

# IMPORTANT:
# Use square brackets for dictionary keys.
# data['b'] works.
# data('b') does NOT work.


# ============================================================
# 15. LOADING PICKLE FILES
# ============================================================

# Pickle is used to save and load Python objects.

# Example:
#
# with open('data.pickle', 'rb') as f:
#     data = pickle.load(f)
#
# 'rb' means read binary.
# pickle.load(f) reads the saved object.
#
# The result is stored in the variable called data.


# ============================================================
# 16. PLOTTING GRAPHS
# ============================================================

# NumPy creates the data.
# Matplotlib displays the graph.

x = np.arange(0, 5, 0.05)
y = np.sin(x ** 2)

plt.plot(x, y)
plt.xlabel("x")
plt.ylabel("sin(x squared)")
plt.title("My First Graph")
plt.show()

# plt.plot() creates the graph.
# plt.show() displays it.


# ============================================================
# 17. DEBUGGING
# ============================================================

# Debugging means finding and fixing errors in your code.

# Python debugger:
#
# import pdb
# pdb.set_trace()
#
# This pauses execution and lets you inspect variables
# and run commands manually.
#
# MATLAB debugger:
#
# keyboard
#
# This pauses the MATLAB script and gives you control
# in the MATLAB command window