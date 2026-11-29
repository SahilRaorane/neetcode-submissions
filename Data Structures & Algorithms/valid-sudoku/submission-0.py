class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen_in_row = [set() for _ in range(9)]
        seen_in_column = [set() for _ in range(9)]
        seen_in_grid = [set() for _ in range(9)]

        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val == ".":
                    continue
                b = (i//3)*3 + (j//3)
                if val in seen_in_row[i] or val in seen_in_column[j] or val in seen_in_grid[b]:
                    return False
                seen_in_row[i].add(val)
                seen_in_column[j].add(val)
                seen_in_grid[b].add(val)
        return True