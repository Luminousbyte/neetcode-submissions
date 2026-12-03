class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lst = []
        for i, n in enumerate(nums):
            lst.append((n,i))
        lst.sort()

        l, r = 0, len(nums)-1
        while l<r:
            total = lst[l][0] + lst[r][0]
            if total < target:
                l += 1
            elif total > target:
                r -= 1
            else:
                return sorted([lst[l][1], lst[r][1]])
        return -1