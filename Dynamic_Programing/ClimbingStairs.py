class Solution:
    def climbStairs(self, n: int) -> int:

        def dfs(step):
            if step == n:
                return 1

            if step > n:
                return 0

            return dfs(step + 1) + dfs(step + 2)

        return dfs(0)
    def memo_climbStairs(self, n: int) -> int:
        memo = {}

        def dfs(step):
            if step == n:
                return 1

            if step > n:
                return 0

            if step in memo:
                return memo[step]

            memo[step] = dfs(step + 1) + dfs(step + 2)

            return memo[step]

        return dfs(0)
    def tabu_climbStairs(self, n: int) -> int:

        if n <= 2:
            return n

        dp = [0] * (n + 1)

        dp[1] = 1
        dp[2] = 2

        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        return dp[n]