class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = collections.defaultdict(list)
        counters = [[0] * (ord('z') - ord('a') + 1) for _ in range(len(strs))]
        for i, s in enumerate(strs):
            for ch in s:
                j = ord(ch) - ord('a')
                counters[i][j] += 1
            key = tuple(counters[i])
            anagrams[key].append(s)
        return [s for _, s in anagrams.items()]

        