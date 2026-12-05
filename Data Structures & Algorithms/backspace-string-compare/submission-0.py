class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def func(text):
            stack = []
            for c in text:
                if c == "#":
                    if stack:
                        stack.pop()
                else:
                    stack.append(c)

            return stack

        return func(s) == func(t)

