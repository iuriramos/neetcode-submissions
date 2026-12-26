class Solution:
    def isValid(self, s: str) -> bool:
        brackets_mapping = { ")" : "(", "]" : "[", "}" : "{" }
        stack = []
        for curr in s:
            if curr in brackets_mapping:
                # should always check before poping
                if not stack:
                    return False
                prev = stack.pop()
                if prev != brackets_mapping[curr]:
                    return False
            else:
                stack.append(curr)
            
        return (len(stack) == 0) # not bool(stack)
