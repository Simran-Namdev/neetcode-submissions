class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        num_to_char = {"2":["a","b","c"],
                        "3":["d", "e", "f"],
                        "4":["g", "h", "i"],
                        "5":["j", "k", "l"],
                        "6":["m", "n", "o"],
                        "7":["p", "q", "r", "s"],
                        "8":["t", "u", "v"],
                        "9":["w", "x", "y", "z"]}
        res = []
        def backtrack(i, j, n):
            if len(n) == len(digits):
                res.append(n)
                return

            if i >= len(digits) or j >= len(num_to_char[digits[i]]):
                return
            
            backtrack(i, j + 1, n)
            n = n + num_to_char[digits[i]][j]
            backtrack(i + 1, 0, n)

        backtrack(0, 0, "")
        return res



        