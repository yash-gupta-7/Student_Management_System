def matrix_add(A, B):
    """Return element-wise sum of two matrices."""
    # Handle dimension mismatch
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return "Dimension mismatch for addition."
    
    return [[a + b for a, b in zip(row_a, row_b)] for row_a, row_b in zip(A, B)]

def matrix_transpose(matrix):
    """Transpose a matrix using nested list comprehension / zip."""
    return [list(col) for col in zip(*matrix)]

def matrix_multiply(A, B):
    """Multiply two matrices using dot product logic."""
    # Number of columns in A must equal number of rows in B
    if len(A[0]) != len(B):
        return "Dimension mismatch for multiplication."
        
    return [[sum(a * b for a, b in zip(row_a, col_b)) 
             for col_b in zip(*B)] 
            for row_a in A]

if __name__ == "__main__":
    # Test 1: 2x2 Matrices
    a = [[1, 2], [3, 4]]
    b = [[5, 6], [7, 8]]
    
    print("Test 1: 2x2 Matrices")
    print("matrix_add(a, b):")
    print(matrix_add(a, b))
    # Expected: [[6, 8], [10, 12]]
    
    print("matrix_transpose(a):")
    print(matrix_transpose(a))
    # Expected: [[1, 3], [2, 4]]
    
    print("matrix_multiply(a, b):")
    print(matrix_multiply(a, b))
    # Expected: [[19, 22], [43, 50]]
    
    print("\n------------------------------")
    
    # Test 2: 2x3 and 3x2 Matrices
    c = [[1, 2, 3], 
         [4, 5, 6]]
         
    d = [[7, 8], 
         [9, 10], 
         [11, 12]]
         
    print("\nTest 2: 2x3 and 3x2 Matrices")
    print("matrix_add(c, d):")
    print(matrix_add(c, d))  # Demonstrating graceful dimension mismatch
    
    print("matrix_transpose(c):")
    print(matrix_transpose(c))
    
    print("matrix_multiply(c, d):")
    print(matrix_multiply(c, d))
