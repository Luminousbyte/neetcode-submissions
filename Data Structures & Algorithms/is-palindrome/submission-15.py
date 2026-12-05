class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_n = ""
        for w in s:
            if w.isalnum() == False:
                continue
            else:
                s_n += w.lower()

        l, r = 0, len(s_n)-1
        while l<=r:
            if s_n[l] != s_n[r]:
                return False
            l += 1
            r -= 1
        return True