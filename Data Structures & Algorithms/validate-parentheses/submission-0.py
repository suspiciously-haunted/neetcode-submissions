class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        legend = {'(':')','{':'}','[':']'}
        for ch in s:
            if ch in ('(', '{', '['):
                stack.append(ch)
            elif stack:
                prev = stack.pop()
                if ch!=legend[prev]:
                    return False
            else:
                return False
        return not stack