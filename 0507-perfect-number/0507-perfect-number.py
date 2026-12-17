class Solution(object):
    def checkPerfectNumber(self, num):
        if num <= 1:
            return False
        divisor_sum = 1
        d = 2
        while d * d <= num:
            if num % d == 0:
                divisor_sum += d
                pair = num // d
                if pair != d:
                    divisor_sum += pair
            d += 1
        return divisor_sum == num