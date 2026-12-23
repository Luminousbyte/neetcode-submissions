class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x
            
        l, r = 0, x//2
        while l<=r:
            mid = l + (r-l)//2
            y = mid ** 2
            if y > x:
                r = mid - 1
            elif y < x:
                l = mid + 1
            else:
                return mid
        return r
