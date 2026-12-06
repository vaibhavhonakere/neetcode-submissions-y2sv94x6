class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for char in s:
            if(char == "]"):
                chars = ""
                # print(stack)
                while(stack and stack[-1] != "["):
                    chars += stack.pop()
                chars = chars[::-1]
                stack.pop()
                # print(stack)
                digit = ""
                while(stack and stack[-1].isdigit()):
                    digit += stack.pop()
                digit = int(digit[::-1])
                # print(digit)
                full_seq = chars * digit
                for c in full_seq:
                    stack.append(c)
                
            else:
                stack.append(char)
        
        return "".join(stack)


