class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq_s1 = {i:0 for i in range(1, 27)}
        freq_s2 = {i:0 for i in range(1, 27)}
        size = len(s1)
        if size>len(s2):
            return False
        for char in s1:
            freq_s1[ord(char)-96]+=1
        for char in s2[:size]:
            freq_s2[ord(char)-96]+=1
        i = 0
        while i < len(s2)-size:
            if freq_s2==freq_s1:
                return True
            freq_s2[ord(s2[i])-96]-=1
            freq_s2[ord(s2[i+size])-96]+=1
            i+=1
        return freq_s1 == freq_s2
            