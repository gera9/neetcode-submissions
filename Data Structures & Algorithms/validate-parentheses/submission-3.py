class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        closed2Open = {
            '[': ']',
            '{': '}',
            '(': ')'
        }

        for c in s:
            if c in closed2Open.keys():
                stack.append(c)

            if c in closed2Open.values():
                if not stack:
                    return False
                    
                open_parentheses = stack.pop()

                if closed2Open[open_parentheses] != c:
                    return False


        return len(stack) == 0