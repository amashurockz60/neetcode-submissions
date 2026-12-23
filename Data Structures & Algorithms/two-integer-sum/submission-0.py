class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        for i in range(len(nums)):
            deficit = target - nums[i]
            if deficit in map:
                return [map[deficit], i]
            map[nums[i]] = i
        return []