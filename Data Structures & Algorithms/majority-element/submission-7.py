class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashmap = defaultdict(int)
        for i in nums:
            hashmap[i] += 1
        print(hashmap)
        lst = []
        for k, v in hashmap.items():
            lst.append((v, k))
        lst.sort()
        return lst[-1][1]