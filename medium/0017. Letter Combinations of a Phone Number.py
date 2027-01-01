class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []

        mapping = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        letters = []
        for digit in digits:
            if digit not in mapping:
                return []
            letters.append(mapping[digit])

        result = ['']
        for group in letters:
            result = [a + b for a in result for b in group]

        print(result)
        return result

solution = Solution()
digits = "234"
result = solution.letterCombinations(digits)