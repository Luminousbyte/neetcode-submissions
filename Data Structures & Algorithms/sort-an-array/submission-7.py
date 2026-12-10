class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        for i in range(len(nums)):
            min_id = i
            for j in range(i + 1, len(nums)):
                if nums[min_id] > nums[j]:
                    min_id = j
            nums[i], nums[min_id] = nums[min_id], nums[i]
        return nums