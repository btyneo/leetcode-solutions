class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        count = {}
        for i, x in enumerate(nums):
            if x not in count:
                count[x] = [i]
            else:
                count[x].append(i)
        for i, x in enumerate(nums):
            potential = target - x
            if (potential in count):
                if count[potential][0] != i:
                    return [i, count[potential][0]]
        