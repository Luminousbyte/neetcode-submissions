class Solution:
    def isPalindrome(self, s: str) -> bool:
        st = ""
        for i in s:
            if i.isalnum():
                st += i.lower()
        print(st)

        l, r = 0, len(st) - 1
        while l<r:
            if st[l] != st[r]:
                return False
            l += 1
            r -= 1
        return True