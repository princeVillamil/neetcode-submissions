class MyQueue:

    def __init__(self):
        self.sOne = []
        self.sTwo = []

    def push(self, x: int) -> None:
        self.sOne.append(x)

    def pop(self) -> int:
        if not self.sTwo:
            while self.sOne:
                self.sTwo.append(self.sOne.pop())

        return self.sTwo.pop()

        
                

    def peek(self) -> int:
        if not self.sTwo:
            while self.sOne:
                self.sTwo.append(self.sOne.pop())

        return self.sTwo[-1]

    def empty(self) -> bool:
        return len(self.sOne) == 0 and len(self.sTwo) == 0


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()