class Solution:
    def reverseWords(self, s: str) -> str:
        words = []
        i, n = 0, len(s)
        
        while i < n:
            # Skip spaces
            while i < n and s[i] == ' ':
                i += 1
            if i == n:
                break
            
            # Find the end of the word
            j = i
            while j < n and s[j] != ' ':
                j += 1
            
            words.append(s[i:j])
            i = j
            
        return " ".join(words[::-1])