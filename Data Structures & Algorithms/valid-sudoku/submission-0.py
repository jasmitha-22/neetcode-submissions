class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seenInColumn = [set() for _ in range(9)]
        seenInRow = [set() for _ in range(9)]
        seenInBox = [[set() for _ in range(3)] for _ in range(3)]
      
        for row in range(9):
            for column in range(9):
                numberInBoard = board[row][column]
                
                if(numberInBoard=="."):
                    continue

                boxRow = row//3
                boxColumn = column//3

                if ((numberInBoard in seenInColumn[column])
                or (numberInBoard in seenInRow[row])
                or (numberInBoard in seenInBox[boxRow][boxColumn])):
                    return False
        
                seenInColumn[column].add(numberInBoard)
                seenInRow[row].add(numberInBoard)
                seenInBox[boxRow][boxColumn].add(numberInBoard)

        return True