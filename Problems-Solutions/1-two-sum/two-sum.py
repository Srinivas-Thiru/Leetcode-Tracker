class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hmap = {}
        for i,a in enumerate(nums):
            if target-a in hmap:
                return [i, hmap[target-a]]
            hmap[a] = i
        return [-1, -1]