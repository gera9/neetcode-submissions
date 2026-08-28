class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count, r_n, c_n = 0, len(grid), len(grid[0])

        def dfs(r: int, c: int) -> None:
            if r < 0 or r >= r_n or c < 0 or c >= c_n or grid[r][c] != '1':
                return

            grid[r][c] = 0
            dfs(r-1, c)
            dfs(r+1, c)
            dfs(r, c+1)
            dfs(r, c-1)

        for r in range(r_n):
            for c in range(c_n):
                if grid[r][c] == '1':
                    count += 1
                    dfs(r, c)

        return count