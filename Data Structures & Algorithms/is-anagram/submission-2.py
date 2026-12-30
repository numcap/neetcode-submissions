class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen_s = {}
        seen_t = {}

        for let in s:
            seen_s[let] = seen_s.get(let, 0) + 1
        for let in t:
            seen_t[let] = seen_t.get(let, 0) + 1

        return seen_s == seen_t
