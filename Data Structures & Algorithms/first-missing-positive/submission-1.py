class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums_set = set(nums)

        for i in range(len(nums) + 1):
            if (i + 1) not in nums:
                return (i + 1)
        