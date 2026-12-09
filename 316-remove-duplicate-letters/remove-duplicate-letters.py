class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        final_ind = {}
        for i in range(len(s)):
            final_ind[s[i]] = i 
        
        stack = []
        chosen = set()
        for i in range(len(s)):
            if ord(s[i]) in chosen:
                continue
            while stack and stack[-1][1] > ord(s[i]) and final_ind[chr(stack[-1][1])] > i:
                chosen.remove(stack.pop()[1])
            if ord(s[i]) not in chosen:
                chosen.add(ord(s[i]))
                stack.append((i, ord(s[i])))
            # print(stack)
        stack = [chr(x[1]) for x in stack]
        return "".join(stack)