class Solution:
    def minOperations(self, logs: List[str]) -> int:
        stack = []

        for i in logs:
            if i != "./" and i != "../":
                stack.append("../")
            elif i == "../" and stack:
                stack.pop()

        return len(stack)