class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        dp = [[n for n in nums], [n for n in nums]]

        for i in range(1, len(nums)):
            dp[0][i] = max(dp[0][i - 1] * nums[i], dp[1][i - 1] * nums[i], nums[i])
            dp[1][i] = min(dp[0][i - 1] * nums[i], dp[1][i - 1] * nums[i], nums[i])

        return max(dp[0])