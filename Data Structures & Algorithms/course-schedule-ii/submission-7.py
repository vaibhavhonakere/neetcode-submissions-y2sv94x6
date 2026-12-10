class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        outdegree = {i:0 for i in range(numCourses)}
        adj_map = {i:[] for i in range(numCourses)}

        for crs, prereq in prerequisites:
            outdegree[crs] += 1
            adj_map[prereq].append(crs)
        
        queue = deque([crs for crs in outdegree if(outdegree[crs] == 0)])

        visit = set()
        ret = []
        while(queue):
            node = queue.popleft()
            visit.add(node)
            ret.append(node)
            for nei in adj_map[node]:
                outdegree[nei] -= 1
                if(outdegree[nei] == 0):
                    queue.append(nei)
        
        return ret if(len(visit) == numCourses) else []
            