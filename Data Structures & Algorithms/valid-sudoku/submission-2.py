class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        set_rows = [set() for _ in range(9)]
        set_cols = [set() for _ in range(9)]
        set_boxes = [set() for _ in range(9)]

        rows, cols = len(board), len(board[0])
        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == ".":
                    continue
                if board[r][c] in set_rows[r] or board[r][c] in set_cols[c] or board[r][c] in set_boxes[r//3 * 3 + c//3]:
                    return False
                set_rows[r].add(board[r][c])
                set_cols[c].add(board[r][c])
                set_boxes[r//3 * 3 + c//3].add(board[r][c])
                
        return True
        