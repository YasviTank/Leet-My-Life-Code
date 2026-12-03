class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # Using the boyer-moorer algorthm
        # Cancelling out the elements, then at the end the element that occurs majority of the time will be left, which will be returned.
        candidate = nums[0]
        votes = 0

        for num in nums:
            if votes == 0:
                candidate = num

            if num == candidate:
                votes += 1
            else:
                votes -= 1

        return candidate