class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self.mergesort(nums, 0, len(nums)-1)
        return nums

    def mergesort(self, nums, left, right):
        if left < right:
            mid = left + (right - left)//2

            self.mergesort(nums, left, mid)
            self.mergesort(nums, mid + 1, right)
            self.merge(nums, left, mid, right)

    def merge(self, nums, left, mid, right):
        n1 = mid - left + 1
        n2 = right - mid

        L = [0] * n1
        R = [0] * n2

        for i in range(n1):
            L[i] = nums[left + i]
        for j in range(n2):
            R[j] = nums[mid + 1 + j]

        i = 0
        j = 0
        k = left

        while i < n1 and j < n2:
            if L[i] <= R[j]:
                nums[k] = L[i]
                i += 1
            else:
                nums[k] = R[j]
                j += 1
            k += 1

        while i < n1:
            nums[k] = L[i]
            i += 1
            k += 1

        while j < n2:
            nums[k] = R[j]
            j += 1
            k += 1