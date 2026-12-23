class Solution:
    def mySqrt(self, x: int) -> int:
        r = x
        while r ** 2 > x:
            r = (r + x//r) >> 1
        return r