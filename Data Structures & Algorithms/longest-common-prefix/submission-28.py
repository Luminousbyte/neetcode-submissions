class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        reference = strs[0]
        for words in range(1, len(strs)):
            letter = 0
            while letter < len(reference):
                if letter >= len(strs[words]) or reference[letter] != strs[words][letter]:
                    reference = reference[:letter]
                    break
                letter += 1
        print(reference)
        return reference