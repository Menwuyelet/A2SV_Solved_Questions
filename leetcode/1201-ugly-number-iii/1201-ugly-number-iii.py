class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        left, right = 1, 2000000000
        def count(num):
            return num//a + num//b + num//c - num//lcm(a,b) - num//lcm(b,c) - num//lcm(a,c) + num//lcm(a,b,c)
        ans = right
        while left <= right:
            mid = (left+right)//2
            if (count(mid) >= n):
                ans = mid
                right = mid-1
            else:
                left = mid + 1
        return ans
        