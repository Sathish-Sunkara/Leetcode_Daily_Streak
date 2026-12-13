class Solution:
    def replaceDigits(self, s: str) -> str:
        li = list(s)
        n = len(s)

        def shift(c , x) :
            return chr(ord(c) + x)

        for i in range(n) :
            if i%2 != 0 :
                li[i] = shift(li[i-1],int(li[i]))
        return "".join(li)
        