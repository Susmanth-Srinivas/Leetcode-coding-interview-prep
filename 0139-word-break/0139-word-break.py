
class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        word_set = set(wordDict)
        max_len = max(len(w) for w in wordDict)
        n = len(s)
        
        # dp[i] is True if s[:i] can be segmented using wordDict
        dp = [False] * (n + 1)
        dp[0] = True
        
        for i in range(1, n + 1):
            # Only check substrings up to max_len characters back
            for j in range(max(0, i - max_len), i):
                if dp[j] and s[j:i] in word_set:
                    dp[i] = True
                    break
                    
        return dp[n]     