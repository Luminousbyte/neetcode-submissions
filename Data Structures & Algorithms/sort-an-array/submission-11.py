import random

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self.quicksort(nums, 0, len(nums)-1)
        return nums

    def partition(self, arr, low, high):
        random_index = random.randint(low, high)

        self.swap(arr, random_index, high)

        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            if arr[j] < pivot:
                i += 1
                self.swap(arr, i, j)

        self.swap(arr, i+1, high)
        return i+1
    
    def swap(self, arr, i, j):
        arr[i], arr[j] = arr[j], arr[i]

    def quicksort(self, arr, low, high):
        if low < high:
            pi = self.partition(arr, low, high)

            self.quicksort(arr, low, pi-1)
            self.quicksort(arr, pi+1, high)