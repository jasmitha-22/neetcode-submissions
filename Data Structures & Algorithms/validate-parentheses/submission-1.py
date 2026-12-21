class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closingBrackets = {')': '(', ']': '[', '}': '{'}

        for char in s:
            if char in closingBrackets:
                if not stack or stack[-1] != closingBrackets[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)

        return True if not stack else False