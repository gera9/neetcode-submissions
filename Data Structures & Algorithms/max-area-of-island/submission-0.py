class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        r_n, c_n = len(grid), len(grid[0])
        max_area = 0

        def dfs(r: int, c: int) -> int:
            if r < 0 or r >= r_n or c < 0 or c >= c_n or grid[r][c] != 1:
                return 0

            grid[r][c] = 0

            return dfs(r-1, c) + dfs(r+1, c) + dfs(r, c+1) + dfs(r, c-1) + 1

        for r in range(r_n):
            for c in range(c_n):
                if grid[r][c] == 1:
                    max_area = max(max_area, dfs(r, c))

        return max_area