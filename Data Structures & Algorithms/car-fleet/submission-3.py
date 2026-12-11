class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [(p, s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)
        stack = []
        for p, s in pair:  # Reverse Sorted Order
            time = (target - p) / s
            stack.append(time)
            if(len(stack) > 1 and stack[-1] <= stack[-2]):
                stack.pop()
            # if(stack and stack[-1] >= time):
            #     continue
            # else:
            #     stack.append(time)
        return len(stack)