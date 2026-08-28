class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        r_n, c_n = len(grid), len(grid[0])
        time, fresh, q = 0, 0, []
        
        for r in range(r_n):
            for c in range(c_n):
                if grid[r][c] == 1:
                    fresh += 1
                
                if grid[r][c] == 2:
                    q.append([r,c])

        directions = [
            [0,1],  # Right
            [0,-1], # Left
            [1,0], # Down
            [-1,0] # Up
        ]

        while q and fresh > 0:
            for i in range(len(q)):
                r, c = q.pop(0)
                for dr, dc in directions:
                    row, col = r+dr, c+dc

                    if row < 0 or row >= r_n or col < 0 or col >= c_n or grid[row][col] != 1:
                        continue
                    
                    grid[row][col] = 2
                    q.append([row, col])
                    fresh -= 1
            time += 1

        return time if fresh == 0 else -1 