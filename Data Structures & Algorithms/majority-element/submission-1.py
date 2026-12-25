class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        curr = nums[0]
        count = 1
        for i in range(1, len(nums)):
            if nums[i] != curr:
                count -= 1
                if count == 0:
                    count = 1
                    curr = nums[i]
            else:
                count += 1
        return curr
