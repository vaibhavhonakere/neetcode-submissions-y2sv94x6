class Solution:
    def minimumTime(self, n: int, relations: List[List[int]], time: List[int]) -> int:
        max_time = time[:]
        adj_map = {i: [] for i in range(n)}
        indegree = {i: 0 for i in range(n)}

        for prereq,crs in relations:
            adj_map[prereq - 1].append(crs - 1)
            indegree[crs - 1] += 1
        
        queue = deque([i for i in adj_map if(indegree[i] == 0)])

        while(queue):
            node = queue.popleft()

            for nei in adj_map[node]:
                indegree[nei] -= 1
                max_time[nei] = max(max_time[nei], max_time[node] + time[nei])
                if(indegree[nei] == 0):
                    queue.append(nei)
        
        return max(max_time)
