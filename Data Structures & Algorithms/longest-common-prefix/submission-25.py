class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        x = strs[0]
        for i in range(len(x)):
            for j in range(1, len(strs)):
                if i >= len(strs[j]) or strs[j][i] != x[i]:
                    return x[:i]
        return x