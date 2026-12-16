class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        # xor = 0

        # for i in nums:
        #     xor ^= i
        #     print(i)

        # return xor

        # Solution that runs in (logn) time complexity:
        low = 0
        high = len(nums) - 1

        while low < high:
            mid = (low + high) // 2

            if mid % 2 != 0:
                mid -= 1
            print(mid)

            if nums[mid] == nums[mid + 1]:
                low = mid+2
            else:
                high = mid

        return nums[low]