class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        indexes = {}
        for i, x in enumerate(nums):
            indexes[x] = i
        for i, x in enumerate(nums):
            potential = target - x
            if potential in indexes and indexes[potential] != i:
                return [i, indexes[potential]]