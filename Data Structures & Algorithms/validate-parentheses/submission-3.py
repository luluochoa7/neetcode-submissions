class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []
        matching = {')': '(', ']': '[', '}': '{'}

        for ch in s:
            if ch not in matching:
                stack.append(ch)
            else:
                if stack and stack[-1] == matching[ch]:
                    stack.pop()
                else:
                    return False
        
        return len(stack) == 0
