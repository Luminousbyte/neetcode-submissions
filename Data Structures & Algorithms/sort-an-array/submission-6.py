class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        for i in range(len(nums)-1):
            min_id = i
            for j in range(i + 1, len(nums)):
                if nums[j] < nums[min_id]:
                    min_id = j
            nums[i], nums[min_id] = nums[min_id], nums[i]
        return nums