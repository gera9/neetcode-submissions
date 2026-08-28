class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count, r_n, c_n = 0, len(grid), len(grid[0])
        visited = set()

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
                    #count += 1
                    #dfs(r, c)
                    if self.bfs(grid, r,c, visited):
                        count += 1

        return count

    def bfs(self, grid: List[List[str]], r: int, c: int, visited: set[List[int]]) -> bool:
        if (r, c) in visited:
            return False

        r_n, c_n = len(grid), len(grid[0])
        q = [(r,c)]
        
        directions = [
            [0, 1],  # Right
            [0, -1],  # Left
            [1, 0],  # Down
            [-1, 0]  # Up
        ]
        while q:
            curr = q.pop(0)
            curr_r, curr_c = curr

            if curr in visited:
                continue
            else:
                visited.add(curr)

            for dr, dc in directions:
                row, col = curr_r+dr, curr_c+dc
                if row < 0 or row >= r_n or col < 0 or col >= c_n or grid[row][col] != '1':
                    continue

                q.append((row, col))

        return True