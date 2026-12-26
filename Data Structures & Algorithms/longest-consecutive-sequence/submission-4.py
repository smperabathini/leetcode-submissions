class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hs = set(nums)
        res = 0
        curr = 0
        for num in hs:
            if num - 1 not in hs:
                curr = 0
                temp = num
                while temp in hs:
                    curr += 1
                    temp += 1
                res = max(res,curr)
        return res
