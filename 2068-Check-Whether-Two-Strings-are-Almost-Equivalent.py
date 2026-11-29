class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        word1_counts = Counter(word1)
        word2_counts = Counter(word2)

        for letter, counts in word1_counts.items():
            if abs(word1_counts[letter] - word2_counts[letter]) >= 4:
                return False
        for letter, counts in word2_counts.items():
            if abs(word1_counts[letter] - word2_counts[letter]) >= 4:
                return False
        return True