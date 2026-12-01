
class Solution(object):
    def constructRectangle(self, area):
        max_w = int(area ** 0.5)
        for w in range(max_w, 0, -1):
            if area % w == 0:
                l = area // w
                return [l, w]