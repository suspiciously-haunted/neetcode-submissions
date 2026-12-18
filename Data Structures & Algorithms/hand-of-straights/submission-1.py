class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        freq = Counter(hand)
        for card in sorted(freq):
            if freq[card] > 0:
                count = freq[card]
                for i in range(groupSize):
                    if freq[card+i]<count:
                        return False
                    freq[card + i] -= count
        return True