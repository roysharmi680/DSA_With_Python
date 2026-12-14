class Solution:
    def count(self, coins, N, amount):
        MOD = 10**9 + 7

        dp = [0] * (amount + 1)
        dp[0] = 1

        for i in range(N):
            for j in range(coins[i], amount + 1):
                dp[j] = (dp[j] + dp[j - coins[i]]) % MOD

        return dp[amount]