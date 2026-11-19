class Solution:
    def checkValidString(self, s: str) -> bool:
        stack = []
        starstack = []
        for i, c in enumerate(s):
            if c=='(':
                stack.append(i)
            elif c==')':
                if len(stack)>0:
                    stack.pop()
                else:
                    if len(starstack)>0:
                        starstack.pop()
                    else:
                        return False
            else:
                starstack.append(i)
        while stack and starstack:
            if stack.pop() > starstack.pop():
                return False
        return not stack
        