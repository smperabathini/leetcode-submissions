class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        curr = -101
        write = 0
        for l in range(len(nums)):
            if nums[l] > curr:
                nums[write] = nums[l]
                curr = nums[l]
                write += 1
        return write


