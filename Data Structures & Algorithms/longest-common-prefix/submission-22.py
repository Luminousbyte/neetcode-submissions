class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        x = strs[0]
        for i in range(1, len(strs)):
            for n in range(len(x)):
                if n >= len(strs[i]) or strs[i][n] != x[n]:
                    x = x[:n]
                    break
        return x