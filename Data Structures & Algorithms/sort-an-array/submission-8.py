class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        for j in range(n):
            i = 1
            while i < n-j:
                if nums[i-1] > nums[i]:
                    nums[i-1], nums[i] = nums[i], nums[i-1]
                i += 1
        return nums