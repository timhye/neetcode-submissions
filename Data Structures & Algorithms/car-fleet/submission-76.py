class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        times = [(position[i], (target - position[i])/speed[i]) for i in range(len(speed))]
        times.sort()
        stk = []
        for i in range(len(times)):
            if stk is None:
                stk.append(times[i][1])
    
            
            while stk and stk[-1] <= times[i][1]:
                stk.pop()
            
            stk.append(times[i][1])

        return len(stk) 