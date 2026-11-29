class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:

        letters = set(word1 + word2)
        count1 = Counter(word1)
        count2 = Counter(word2)

        for letter in letters:
            if abs(count1[letter] - count2[letter]) >= 4:
                return False
        return True