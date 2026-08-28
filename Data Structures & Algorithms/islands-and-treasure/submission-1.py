class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        """[
            [2147483647,2147483647,2147483647],
            [2147483647,-1        ,2147483647],
            [0         ,2147483647,2147483647]
        ]
        [[2,3,4],
         [1,-1,3],
         [0,1,2]
        ]
        """

        r_n, c_n = len(grid), len(grid[0])
        visited = set()
        
        def bfs(r:int, c:int, count:int = 0)-> None:
            q = [(r, c)]
            count = {(r, c): 0}

            while q:
                curr = q.pop(0)
                curr_r, curr_c = curr

                if curr_r < 0 or curr_r >= r_n or curr_c < 0 or curr_c >= c_n or grid[curr_r][curr_c] == -1:
                    continue

                if curr in visited:
                    continue
                else:
                    visited.add(curr)

                steps = count[curr]

                if steps < grid[curr_r][curr_c]:
                    grid[curr_r][curr_c] = steps

                neighbors = [
                    (curr_r-1, curr_c),  # Top
                    (curr_r, curr_c+1),  # Right
                    (curr_r+1, curr_c),  # Down
                    (curr_r, curr_c-1)  # Left
                ]

                for neighbor in neighbors:
                    q.append(neighbor)
                    count[neighbor] = steps + 1
        
        for r in range(r_n):
            for c in range(c_n):
                if grid[r][c] == 0:
                    bfs(r, c)
                    visited.clear()