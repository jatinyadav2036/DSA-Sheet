
class Solution(object):
    def commonChars(self, words):
        """
        :type words: List[str]
        :rtype: List[str]
        """
        common = [float('inf')] * 26

        for word in words:
            count = [0] * 26

            for ch in word:
                count[ord(ch) - ord('a')] += 1

            for i in range(26):
                common[i] = min(common[i], count[i])

        result = []

        for i in range(26):
            for _ in range(common[i]):
                result.append(chr(i + ord('a')))

        return result
