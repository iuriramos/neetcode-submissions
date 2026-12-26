class Solution:
    def isValid(self, s: str) -> bool:
        open_brackets = '( { ['.split()
        closed_brackets = ') } ]'.split()
        stack = []
        for curr in s:
            if curr in open_brackets:
                stack.append(curr)
            elif curr in closed_brackets:
                # should always check before poping
                if not stack:
                    return False
                prev = stack.pop()
                if open_brackets.index(prev) != closed_brackets.index(curr):
                    return False
            else:
                ValueError(f'{s} should only consist of open and closed brackets')
        return (len(stack) == 0) # not bool(stack)
