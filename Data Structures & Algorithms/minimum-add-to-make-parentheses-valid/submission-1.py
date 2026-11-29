class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        open_b = 0
        add = 0

        if s == "":
            return 0

        for ch in s:
            if ch == '(':
                open_b+=1
            else:
                if open_b > 0:
                    open_b -= 1
                else:
                    add += 1
        
        return open_b+add