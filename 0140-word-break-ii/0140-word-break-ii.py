

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        word_set = set(wordDict)
        max_len = max((len(w) for w in wordDict), default=0)
        memo: dict[int, list[str]] = {}

        def backtrack(start: int) -> list[str]:
            if start == len(s):
                return [""]
            if start in memo:
                return memo[start]

            sentences: list[str] = []
            end_limit = min(len(s), start + max_len)

            for end in range(start + 1, end_limit + 1):
                word = s[start:end]
                if word in word_set:
                    for rest in backtrack(end):
                        if rest:
                            sentences.append(f"{word} {rest}")
                        else:
                            sentences.append(word)

            memo[start] = sentences
            return sentences

        return backtrack(0)