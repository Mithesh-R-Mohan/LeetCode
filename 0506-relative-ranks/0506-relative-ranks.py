class Solution(object):
    def findRelativeRanks(self, score):
        medals = ("Gold Medal", "Silver Medal", "Bronze Medal")
        order = sorted(range(len(score)), key=lambda i: -score[i])
        res = [''] * len(score)
        for rank, idx in enumerate(order):
            res[idx] = medals[rank] if rank < 3 else str(rank + 1)
        return res