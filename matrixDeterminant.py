def get_matrix():
    n = int(input("Enter the size of the square matrix (n): "))
    print("Enter the matrix row by row, with elements separated by SPACES:")
    matrix = []
    for i in range(n):
        row = list(map(int, input(f"Row {i+1}: ").split()))
        if len(row) != n:
            print("Error: Each row must have exactly", n, "elements.")
            return None
        matrix.append(row)
    return matrix

def determinant(matrix):
    n = len(matrix)
    mat = [row[:] for row in matrix]
    det = 1
    for i in range(n):
        pivot_row = None
        for r in range(i, n):
            if mat[r][i] != 0:
                pivot_row = r
                break
        if pivot_row is None:
            return 0
        if pivot_row != i:
            mat[i], mat[pivot_row] = mat[pivot_row], mat[i]
            det *= -1
        det *= mat[i][i]
        for r in range(i + 1, n):
            if mat[r][i] == 0:
                continue
            factor = mat[r][i] // mat[i][i]
            for c in range(i, n):
                mat[r][c] -= factor * mat[i][c]
    return det

def main():
    matrix = get_matrix()
    if matrix is None:
        return
    det = determinant(matrix)
    print("Determinant:", det)

if __name__ == "__main__":

    main()
