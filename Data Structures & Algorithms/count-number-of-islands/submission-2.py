class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #track size of the grid
        rows, cols = len(grid), len(grid[0])
        total_islands: int = 0
        visited = set()
        bfs = deque()
        for r in range(rows):
            for c in range(cols):
                if (r, c) in visited or grid[r][c] == "0":
                    continue 
                else:
                    bfs.append((r,c))
                    while bfs:
                        row,col = bfs.popleft()
                        if (row < 0 or row >= rows or col < 0 or col >= cols or
                                (row, col) in visited or grid[row][col] == "0"):
                            continue
                        else:
                           visited.add((row,col))
                           bfs.extend([
                            (row + 1, col),
                            (row - 1, col),
                            (row, col + 1),
                            (row, col - 1)
                           ]) 
                    total_islands += 1
        return total_islands
                        
        