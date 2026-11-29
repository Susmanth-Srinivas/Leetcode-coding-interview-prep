class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        # start with a copy of the bottom row
        dp = triangle[-1][:]

        # go from the second to last row up to the top
        for row in range(len(triangle) - 2, -1, -1):
            for i in range(len(triangle[row])):
                dp[i] = triangle[row][i] + min(dp[i], dp[i + 1])

        return dp[0]