class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for i in strs:
            encoded += f"{i}-"
        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []
        word = ""
        for i in s:
            if i == "-":
                decoded.append(word)
                word = ""
            else: word += i
        return decoded
