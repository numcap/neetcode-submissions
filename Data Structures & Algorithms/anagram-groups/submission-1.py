class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        seen = defaultdict(list) # (Counter as frozenset): index

        for i, s in enumerate(strs):
            key = frozenset(Counter(s).items())
            seen[key].append(s)

        return list(seen.values())

        