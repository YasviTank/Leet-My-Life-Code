class Solution(object):
    def generate(self, numRows):
        """
        :type numRows: int
        :rtype: List[List[int]]
        """
        triangle = []

        for row_index in range(numRows):
            row = [1] * (row_index + 1)

            for col in range(1, row_index):
                previous = triangle[row_index - 1]
                row[col] = previous[col - 1] + previous[col]

            triangle.append(row)

        return triangle