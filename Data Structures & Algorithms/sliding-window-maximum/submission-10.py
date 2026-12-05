class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q=deque()
        res = []

        for r, val in enumerate(nums):
            while q and q[0] <= r-k:
                q.popleft()

            while q and nums[q[-1]] < val:
                q.pop()

            q.append(r)
            if r>=k-1:
                res.append(nums[q[0]])

        return res