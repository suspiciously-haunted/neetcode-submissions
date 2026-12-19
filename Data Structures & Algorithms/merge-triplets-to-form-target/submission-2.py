class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        valid = [t for t in triplets if (t[0]<=target[0] and t[1]<=target[1] and t[2]<=target[2])]
        if not valid: return False
        max_0 = max(t[0] for t in valid)
        max_1 = max(t[1] for t in valid)
        max_2 = max(t[2] for t in valid)
        return max_0==target[0] and max_1==target[1] and max_2==target[2]