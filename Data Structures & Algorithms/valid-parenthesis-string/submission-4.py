class Solution:
    def checkValidString(self, s: str) -> bool:
        left = []
        star = []
        for i, ch in enumerate(s):
            if ch=="(":
                left.append(i)
            elif ch==")":
                if not left:
                    if not star:
                        return False
                    star.pop()
                else: 
                    left.pop()
            else:
                star.append(i)
        if not left:
            return True
        while star and left and star.pop()>left.pop():
            continue
        if left:
            return False
        return True