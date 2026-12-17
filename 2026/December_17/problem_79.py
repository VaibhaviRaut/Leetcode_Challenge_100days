# 79. Word Search

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
       
        rows = len(board)
        cols = len(board[0])

        print(f"rows: {rows}")
        print(f"cols: {cols}")

        if not board: 
            print("Board is Empty!")
            return False

        def dfs(r, c, index):
            # Entire word has been found
            if index == len(word):
                print(f"index: {index}")
                print(f"len(word): {len(word)}")
                return True
            
            # Check boundaries and character match
            if (r < 0 or r >= rows or
                c < 0 or c >= cols or
                board[r][c] != word[index]):
                
                return False
            
            # Mark the current cell as visited
            temp = board[r][c]
            board[r][c] = "#"

            # Explore all four directions
            found = (
                dfs(r + 1, c, index + 1) or
                dfs(r - 1, c, index + 1) or
                dfs(r, c + 1, index + 1) or
                dfs(r, c - 1, index + 1)
            )

            # Restore the cell (backtracking)
            board[r][c] = temp

            return found
        
        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True

        return False
