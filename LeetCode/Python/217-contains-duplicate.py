class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        hash_set = {}
        for num in nums:
            if hash_set.get(num, False):
                return True
            hash_set[num] = 1
        return False