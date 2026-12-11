class Solution(object):
    def convertToBase7(self, num):
        if num == 0:
            return "0"
        s = ""
        if num < 0:
            s = "-"
            num = -num
        r = ""
        while num > 0:
            r = str(num % 7) + r
            num //= 7
        return s + r