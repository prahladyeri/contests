import math

class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1   #  2147483647
        INT_MIN = -2**31       # -2147483648
        q_max = math.trunc(INT_MAX / 10)  #  214748364
        q_min = math.trunc(INT_MIN / 10)  # -214748364

        rev = 0
        while x != 0:
            pop = int(math.fmod(x, 10))
            x = int(x / 10)

            if rev > q_max or (rev == q_max and pop > 7):
                return 0
            if rev < q_min or (rev == q_min and pop < -8):
                return 0

            rev = rev * 10 + pop

        return rev
        
t = Solution()
print(t.reverse(10))
print(t.reverse(-120))
print(t.reverse(-1563847412))