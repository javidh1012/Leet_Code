class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        count = 0
        for r in range(len(grid)):
            for c in range(len(grid)):
                row = grid[r]
                col=[]
                for i in range(len(grid)):
                    col.append(grid[i][c])
                if row == col:
                    count+=1
        return count
