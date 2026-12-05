class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for op in tokens:
            if op == "+":
                stack.append(stack.pop() + stack.pop())
            elif op == "-":
                a,b = stack.pop(), stack.pop()
                stack.append(b - a)
            elif op == "*":
                stack.append(stack.pop() * stack.pop())
            elif op == "/":
                a,b = stack.pop(), stack.pop()
                stack.append(int(float(b)/a))
            else:
                stack.append(int(op))
            print(stack, op)

        return stack[0]

        
            

        
        return 5
            
