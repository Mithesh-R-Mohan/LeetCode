class Solution:
  def findRelativeRanks(self, score):
    n = len(score)
    indexed_scores = sorted(enumerate(score), key=lambda x: x[1], reverse=True)
    result = [""] * n
    medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]
    for rank, (orig_idx, _) in enumerate(indexed_scores):
      if rank < 3:
        result[orig_idx] = medals[rank]
      else:
        result[orig_idx] = str(rank + 1)
    return result