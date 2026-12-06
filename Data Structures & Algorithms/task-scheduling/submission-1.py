class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # initiate max heap to push task with most frequency first to the top
        # cooldown queue (cnt, ready_time) to store tasks that just run but not ready until readytime<=time
        # plan:
        # pop task from heap
        # decrement cnt (+1)
        # if cnt < 0 (max_heap so negate) then push to queue with (cnt, cycles+n)
        # T: O(mlogk) where m is number of tasks and k is 26 characters abcxyz
        # O: O(k)

        heap = []
        cooldown = deque()
        count = Counter(tasks)
        time = 0
        for val in count.values():
            heapq.heappush(heap, -val)
        
        while heap or cooldown:
            time+=1
            if heap:
                cnt = heapq.heappop(heap) + 1
                if cnt < 0:
                    cooldown.append((cnt, time+n))
            else:
                time = cooldown[0][1]
            if cooldown and cooldown[0][1] == time:
                ready_cnt, _ = cooldown.popleft()
                heapq.heappush(heap, ready_cnt)
        
        return time
