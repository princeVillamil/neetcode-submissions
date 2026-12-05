class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        res = 0

        for i in operations:
            if i == "+" and stack:
                res += stack[-1] + stack[-2]
                stack.append(stack[-1] + stack[-2])
            elif i == "D" and stack:
                res += (2 * stack[-1])
                stack.append(2 * stack[-1])
            elif i == "C" and stack:
                res-=stack.pop()
            else: 
                res+=int(i)
                stack.append(int(i))
            print(stack)

        
        return res