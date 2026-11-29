class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
            
        phone = {
            "2": "abc",
            "3": "def", 
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        cur, res = [], []

        def backtrack(idx):
            if idx == len(digits):
                res.append(''.join(cur))
                return
            
            for char in phone[digits[idx]]:
                cur.append(char)
                backtrack(idx+1)
                cur.pop()


        backtrack(0)
        return res