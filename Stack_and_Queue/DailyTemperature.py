class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev_i = stack.pop()
                ans[prev_i] = i - prev_i
            stack.append(i)

        return ans
    
    def bruteforce_dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        ans = [0] * n

        for i in range(n):
            for j in range(i + 1, n):
                if temperatures[j] > temperatures[i]:
                    ans[i] = j - i
                    break

        return ans
    def dp_dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        dp = [0] * n

        for i in range(n - 2, -1, -1):
            j = i + 1

            while j < n and temperatures[j] <= temperatures[i]:
                if dp[j] == 0:
                    j = n
                    break

                j += dp[j]

            if j < n:
                dp[i] = j - i

        return dp