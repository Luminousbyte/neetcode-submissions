class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lst = defaultdict(list)
        for words in strs:
            lst["".join(sorted(words))].append(words)
        return list(lst.values())