class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        pos_dict = {}
        for pos, val in enumerate(nums):
            if val not in pos_dict:
                pos_dict[val] = pos 
        for pos, val in enumerate(nums):
            potential = target - val 
            if (potential) in pos_dict and pos_dict[potential] != pos:
                return ([pos, pos_dict[potential]])