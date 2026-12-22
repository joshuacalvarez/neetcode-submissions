class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # convert s to a key and t to a key and return if theyre equal
        return sorted(s) == sorted(t)