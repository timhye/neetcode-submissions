import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        tmp = []
        res = []
        for i in range(len(points)):
            tmp.append((points[i][0]**2 + points[i][1]**2, points[i]))
        heapq.heapify(tmp)
        for i in range(k):
            res.append(heapq.heappop(tmp)[1])
        
        return res
        


        
        