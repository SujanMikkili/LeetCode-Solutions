class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = set()
        cols = set()
        boxes = set()

        for i in range(9):
            for j in range(9):
                num = board[i][j]
                if num == ".":
                    continue
                if (i, num) in rows:
                    return False
                if (j, num) in cols:
                    return False
                if (i//3, j//3, num) in boxes:
                    return False
                rows.add((i, num))
                cols.add((j, num))
                boxes.add((i//3, j//3, num))
        return True