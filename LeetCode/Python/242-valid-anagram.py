class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_count, t_count = {}, {}
        for i in range(len(s)):
            s_count[s[i]] = s_count.get(s[i], 0) + 1
            t_count[t[i]] = t_count.get(t[i], 0) + 1
        
        # return s_count == t_count
        for key in s_count:
            if key not in t_count or s_count[key] != t_count[key]:
                return False
        return True