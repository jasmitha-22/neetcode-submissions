from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seenInColumn = defaultdict(set)
        seenInRow = defaultdict(set)
        seenInBox = defaultdict(set)
      
        for row in range(9):
            for column in range(9):
                numberInBoard = board[row][column]
                
                if(numberInBoard=="."):
                    continue

                boxKey = (row//3, column//3)

                if ((numberInBoard in seenInColumn[column])
                or (numberInBoard in seenInRow[row])
                or (numberInBoard in seenInBox[boxKey])):
                    return False
        
                seenInColumn[column].add(numberInBoard)
                seenInRow[row].add(numberInBoard)
                seenInBox[boxKey].add(numberInBoard)

        return True