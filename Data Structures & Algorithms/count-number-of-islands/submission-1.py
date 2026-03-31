class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        '''
        DFS Approach : TC:O(m*n) SC:O(m*n)
        '''
        if not grid: 
            return 0
        
        rows,cols = len(grid),len(grid[0])
        island_count = 0

        def dfs(r,c):
            #base case
            if r < 0 or r>= rows or c < 0 or c >= cols or grid[r][c] == "0":
                return 0
            
            #mark the current cell as '0' to avoid re-visiting
            grid[r][c] = "0"

            #visit all four neighbors
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)

            #
        for r in range(rows):
            for c in range(cols):
                #If Island found
                if grid[r][c] == "1":
                    island_count += 1
                    #use dfs to sink the entire island
                    dfs(r,c)

        return island_count

