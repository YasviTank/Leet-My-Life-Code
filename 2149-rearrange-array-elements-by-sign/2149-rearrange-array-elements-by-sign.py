class Solution(object):
    def rearrangeArray(self, nums):
        result = [0] * len(nums)
        positive_index = 0
        negative_index = 1

        for num in nums:
            if num > 0:
                result[positive_index] = num
                positive_index += 2
            else:
                result[negative_index] = num
                negative_index += 2

        return result