class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        st = ""
        l1, l2 = 0, 0
        while l1 < len(word1) and l2 < len(word2):
            st += word1[l1]
            st += word2[l2]
            l1 += 1
            l2 += 1
        
        if len(word1) > len(word2):
            st = st + word1[l1:len(word1)]
        elif len(word1) < len(word2):
            st = st + word2[l2:len(word2)]
        return st    