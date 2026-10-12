class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # idea:
        # traverse from each treasure chest
        # for each level/breadth, increase the distance by 1
        # this distance is the distance of that spefic land to the chest
        # repeat for all treasure chests

        rows = len(grid)
        cols = len(grid[0])

        def explore(queue):
            
            directions = [
                [0, 1],
                [0, -1],
                [1, 0],
                [-1, 0]
            ]

            while queue:
                size = len(queue)
                for _ in range(size):
                    r, c, distance = queue.popleft()
                    grid[r][c] = distance

                    for d in directions:
                        nr, nc = r + d[0], c + d[1]
                        if (nr, nc) not in visited:
                            if nr >= 0 and nr < rows and nc >= 0 and nc < cols and grid[nr][nc] != -1 and grid[nr][nc] != 0:
                                queue.append([nr, nc, distance + 1])
                                visited.add((nr, nc))
                
        visited = set()
        queue = deque()
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0:
                    queue.append([row, col, 0])
                    visited.add((row, col))
        
        explore(queue)
