class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        prefix_counts = {0: 1}
        current_sum = 0
        count = 0

        for num in nums:
            current_sum += num
            count += prefix_counts.get(current_sum - k, 0)
            prefix_counts[current_sum] = prefix_counts.get(current_sum, 0) + 1

        return count