class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        consec_ones = 0
        ones = 0
        for values in  nums:
            if values == 1:
                ones += 1
                if ones > consec_ones:
                    consec_ones = ones
            else:
                ones = 0
        return consec_ones
        max_one = 0
        current_one = 0
        for num in nums:
            if num == 1:
                current_one += 1
                if max_one < current_one:
                    max_one = current_one
            else:
                current_one = 0
        return max_one