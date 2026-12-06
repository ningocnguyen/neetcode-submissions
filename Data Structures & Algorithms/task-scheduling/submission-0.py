class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cycles = 0
        cooldown = deque()
        count = {"A": 2, "B": 2}
        count = Counter(tasks)
        max_heap = []
        for val in count.values():
            heapq.heappush(max_heap, -val)
        # max_heap = [-2, -2]

        while max_heap or cooldown:
            cycles+=1
            if max_heap:
                cnt = heapq.heappop(max_heap) + 1
                if cnt<0:
                    cooldown.append((cnt, cycles+n))
            else:
                cycles = cooldown[0][1]
            
            if cooldown and cooldown[0][1] == cycles:
                ready_cnt, _ = cooldown.popleft()
                heapq.heappush(max_heap, ready_cnt)

        return cycles