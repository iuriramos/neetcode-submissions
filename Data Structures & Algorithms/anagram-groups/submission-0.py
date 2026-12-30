class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = collections.defaultdict(list)
        for s in strs:
            counter = collections.Counter(s)
            key = frozenset(counter.items())
            anagrams[key].append(s)
        return [s for _, s in anagrams.items()]

        