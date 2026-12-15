class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for i in range(9)]
        columns = [set() for i in range(9)]
        box_pos = [set() for i in range(9)]
        
        for r in range(9):
            for c in range(9):
                num = board[r][c]
                if num == ".":
                    continue
                
                box = r//3 * 3  + c//3
                # print('box',r,c,box)
                if num in rows[r] or num in columns[c] or num in box_pos[box]:
                    return False
                    # pass
                
                rows[r].add(num)
                columns[c].add(num)
                box_pos[box].add(num)
                
        return True