# from collections import defaultdict

# Solution #1 (Not optimal)
# class Solution:
#     def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
#         res = {}
#         # res = defaultdict(list)
#         for s in strs:
#             s_key = "".join(sorted(s))
#             if s_key not in res:
#                 res[s_key] = []
#             res[s_key].append(s)
#         return list(res.values())

# Solution #2
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # res = defaultdict(list)
        res = {}
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord("a")] += 1
            count_key = tuple(count)
            if count_key not in res:
                res[count_key] = []
            res[count_key].append(s)
        return list(res.values())


# print(Solution().groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
