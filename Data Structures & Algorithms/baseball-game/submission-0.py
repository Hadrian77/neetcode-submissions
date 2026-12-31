class Solution:
    def calPoints(self, operations: List[str]) -> int:
        
        result = []
        stack = deque(operations)
        while stack:

            instruction = stack.popleft()

            if instruction == "+":
                result.append(result[-1] + result[-2])

            elif instruction == "D":
                result.append(result[-1] * 2)
            
            elif instruction == "C":
                result.pop(-1)
            
            else:
                result.append(int(instruction))

        return sum(result)