from _heapq import heappushpop
class Solution:
    def countPaths(self, n: int, roads: List[List[int]]) -> int:
        number_of_ways = [0]*n
        weight = [float("inf")]*n
        adj_map = {i:[] for i in range(n)}
        MOD = 1000000007

        for src, dest, w in roads:
            adj_map[src].append([dest, w])
            adj_map[dest].append([src, w])
        
        weight[0] = 0
        number_of_ways[0] = 1

        visited = set()
        min_heap = [(0,0)]
        while(min_heap):
            dist, node = heapq.heappop(min_heap)
            if(dist > weight[node]):
                continue
            for nei, w in adj_map[node]:
                new_time = w + dist
                if(weight[nei] > new_time):
                    weight[nei] = new_time
                    number_of_ways[nei] = number_of_ways[node]
                    heapq.heappush(min_heap, (new_time, nei))
                elif(weight[nei] == new_time):
                    number_of_ways[nei] = (
                        number_of_ways[nei] + number_of_ways[node]
                    ) % MOD
                
        
        return number_of_ways[n - 1]
