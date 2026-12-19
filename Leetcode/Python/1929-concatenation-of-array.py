class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        # method #1
        # ans = nums + nums
        # return ans

        # method #2
        nums_len = len(nums)
        ans = [0] * (2 * nums_len)
        for i in range(nums_len):
            ans[i] = nums[i]
            ans[i + nums_len] = nums[i]
        return ans