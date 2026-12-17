class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        lst = []
        for i in range(2):
            for j in nums:
                lst.append(j)
        return lst