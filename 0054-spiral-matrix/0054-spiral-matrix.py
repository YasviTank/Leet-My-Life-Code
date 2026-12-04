class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        result = []

        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1

        while top <= bottom and left <= right:
            # Walk right across the top row
            for col in range(left, right + 1):
                result.append(matrix[top][col])
            top += 1

            # Walk down the right column
            for row in range(top, bottom + 1):
                result.append(matrix[row][right])
            right -= 1

            # Walk left across the bottom row if a row remains
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    result.append(matrix[bottom][col])
                bottom -= 1

            # Walk up the left column if a column remains
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    result.append(matrix[row][left])
                left += 1

        return result