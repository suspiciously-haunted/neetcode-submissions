from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand)%groupSize: return False
        freq = Counter(hand)
        for minval in sorted(freq):
            count = freq[minval]
            if count<=0:
                continue
            for i in range(groupSize):
                if freq[minval+i]<count:
                    return False
                freq[minval+i]-=count
        return True