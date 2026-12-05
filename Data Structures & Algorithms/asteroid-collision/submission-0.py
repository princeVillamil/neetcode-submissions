class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:

        stack = []

        for i in asteroids:
            while stack and i < 0 and stack[-1] > 0:
                change = stack[-1] + i

                if change>0:
                    i=0
                elif change<0:
                    stack.pop()
                else:
                    stack.pop()
                    i=0
            if i: stack.append(i)
        return stack
                    