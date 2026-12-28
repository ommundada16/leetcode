class Solution:

    def isValid(self, s: str) -> bool:

        n = len(s)

        if n%2 == 1:
            return False

        stack = list()

        check = {'(':')', '[':']','{':'}'}

        for char in s:
            if char in "({[":
                stack.append(char)

            # if char in ")}]":
            else:
                if len(stack) == 0:
                    return False

                x = stack.pop()

                if char != check[x]:
                    return False

        if len(stack) == 0:
            return True 
        else:
            return False
        