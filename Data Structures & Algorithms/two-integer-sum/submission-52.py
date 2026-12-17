class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lst = []
        for i, v in enumerate(nums):
            lst.append((v, i))
        lst.sort()
        print(lst)

        l, r = 0, len(lst)-1

        while l < r:
            total = lst[l][0] + lst[r][0]
            if total < target:
                l += 1
            elif total > target:
                r -= 1
            else:
                print([lst[l][1], lst[r][1]])
                return sorted([lst[l][1], lst[r][1]])
        return -1
