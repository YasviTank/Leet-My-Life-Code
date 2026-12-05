

class Solution(object):
    def rotate(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)

        # Reverse each row using slicing.
        for row in matrix:
            row[:] = row[::-1]

        # Swap across the top-right to bottom-left diagonal.
        for r in range(n):
            for c in range(n - 1 - r):
                other_r = n - 1 - c
                other_c = n - 1 - r
                matrix[r][c], matrix[other_r][other_c] = (
                    matrix[other_r][other_c],
                    matrix[r][c],
                )