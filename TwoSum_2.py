class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_map = {}
        for i in range(0, len(nums)):
            complement = target - nums[i]
            if complement in index_map:
                return [i, index_map[complement]]
            index_map[nums[i]] = i
        return None