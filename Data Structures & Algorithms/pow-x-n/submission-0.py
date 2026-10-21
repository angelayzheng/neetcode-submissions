class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1

        if n == 1:
            return x

        res = self.myPow(x, abs(n) // 2)
        res = res * res

        if n % 2 == 1:
            res *= x

        if n < 0:
            return 1 / res

        return res
        