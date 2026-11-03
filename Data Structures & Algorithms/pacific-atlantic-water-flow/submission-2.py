class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # two parts:
        # 1. is it reachable to pacific?
        # 2. is it reachable to atlantic?
        # any cell is reachable from pacific if we start at a cell in the pacific and run dfs
        # condition to add a cell to dfs stack is if that cell is equal or higher
        # if it is, set pacific[cell] = True
        # similarly for the atlantic, start at border cells
        # and set atlantic[cell] = True for all cells that can be visited
        # then, if a cell is visitd by both the pacific and atlantic, then water can flow to both

        rows = len(heights)
        cols = len(heights[0])

        pacific = set() # O(1) lookups using a set
        atlantic = set()

        # create the visit calls
        def dfs(heights, row, col, seen):
            directions = [
                [1,0],
                [-1,0],
                [0,-1],
                [0,1]
            ]

            stack = [[row,col]]
            while stack:
                r, c = stack.pop()
                seen.add((r, c)) # this cell was reached from a border, that means it's possible for this ocean
                for d in directions:
                    nr = r + d[0]
                    nc = c + d[1]
                    
                    # only look for >= neighboring cells because the cell must flow from that cell to the ocean
                    if nr >= 0 and nr < rows and nc >= 0 and nc < cols and heights[nr][nc] >= heights[r][c] and (nr, nc) not in seen:
                        stack.append([nr, nc])

        # let's have the top and left borders be the pacific ocean
        for row in range(rows):
            for col in range(cols):
                if row == 0 or col == 0:
                    dfs(heights, row, col, pacific)
        
        # let's have the bottom and right borders be the atlantic ocean
        for row in range(rows):
            for col in range(cols):
                if row == rows - 1 or col == cols - 1:
                    dfs(heights, row, col, atlantic)
        
        # now we should have all cells that are visited by pacific and atlantic
        # and we can traverse through the array and find the cells visited by both
        res = []
        for row in range(rows):
            for col in range(cols):
                if (row, col) in pacific and (row, col) in atlantic:
                    res.append([row, col])
        
        return res