class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        i = 2
        res = []
        while i > 0:
            for n in nums:
                res.append(n)
            i -= 1
        return res