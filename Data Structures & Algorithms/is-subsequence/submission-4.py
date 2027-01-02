class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        stack = []
        if len(s) > len(t): 
            return False


        for char in s:
            stack.append(char)
        for i in range(len(t)-1,-1,-1):
            print(stack)
            if stack and stack[-1] == t[i]:
                stack.pop()

        
        return len(stack) == 0
