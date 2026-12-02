# Time & Space Complexity
# Time complexity: O(n)
# Space complexity: O(n)


class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {"}": "{", ")": "(", "]" : "["} 

        for c in s:
            if c in pairs:
                if stack and stack[-1] == pairs[c]:
                    stack.pop()
                else: return False
            else: 
                stack.append(c)

        return True if not stack else False

        

