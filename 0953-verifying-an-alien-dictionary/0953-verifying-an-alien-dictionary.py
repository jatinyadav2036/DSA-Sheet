
class Solution(object):
    def isAlienSorted(self, words, order):
        """
        :type words: List[str]
        :type order: str
        :rtype: bool
        """

        # Store the ranking of each character
        rank = {}

        for i, char in enumerate(order):
            rank[char] = i

        # Compare adjacent words
        for i in range(len(words) - 1):
            word1 = words[i]
            word2 = words[i + 1]

            # Compare characters one by one
            for j in range(min(len(word1), len(word2))):

                if word1[j] != word2[j]:
                    if rank[word1[j]] > rank[word2[j]]:
                        return False
                    break

            # If word2 is a prefix of word1, order is invalid
            else:
                if len(word1) > len(word2):
                    return False

        return True
