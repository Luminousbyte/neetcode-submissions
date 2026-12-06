class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        x = strs[0]
        for i in range(1, len(strs)):
            for j in range(len(x)):
                if j >= len(strs[i]) or strs[i][j] != x[j]:
                    x = x[:j]
                    break
        return x