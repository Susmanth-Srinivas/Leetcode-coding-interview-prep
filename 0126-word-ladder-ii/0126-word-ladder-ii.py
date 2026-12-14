class Solution:
    def findLadders(
        self, beginWord: str, endWord: str, wordList: list[str]
    ) -> list[list[str]]:
        from collections import defaultdict

        word_set = set(wordList)
        if endWord not in word_set:
            return []

        parents: dict[str, list[str]] = defaultdict(list)
        current_level = {beginWord}
        found = False

        while current_level and not found:
            word_set -= current_level
            next_level = set()

            for word in current_level:
                for i in range(len(word)):
                    prefix, suffix = word[:i], word[i + 1 :]
                    for ch in "abcdefghijklmnopqrstuvwxyz":
                        if ch == word[i]:
                            continue
                        candidate = prefix + ch + suffix
                        if candidate in word_set:
                            next_level.add(candidate)
                            parents[candidate].append(word)
                            if candidate == endWord:
                                found = True

            current_level = next_level

        if not found:
            return []

        results: list[list[str]] = []
        path = [endWord]

        def backtrack(curr: str) -> None:
            if curr == beginWord:
                results.append(path[::-1])
                return
            for prev in parents[curr]:
                path.append(prev)
                backtrack(prev)
                path.pop()

        backtrack(endWord)
        return results