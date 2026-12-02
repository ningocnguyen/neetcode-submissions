class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if grid[0][0] != 0 or grid[n-1][n-1] != 0:
            return -1

        q = deque([(0,0,1)])
        grid[0][0] = 1

        directions = [
            (-1,-1),
            (-1,0),
            (-1,1),
            (0,-1),
            (0,1),
            (1,-1),
            (1,0),
            (1,1)
        ]

        while q:
            r,c,count = q.popleft()
            if r == n-1 and c == n-1:
                return count
            
            for dr, dc in directions:
                nr, nc = dr+r, dc+c
                if 0<=nr<n and 0<=nc<n and grid[nr][nc] == 0:
                    grid[nr][nc] = 1
                    q.append((nr,nc,count+1))

        return -1