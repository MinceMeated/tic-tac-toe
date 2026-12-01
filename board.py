
class Board:
    def __init__(self):
        self.data = [["e","e","e"],["e","e","e"],["e","e","e"]]

    def placeXO(self, symbol, row, column):
        if not (1 <= row <= 3) or not (1 <= column <= 3):
            #print("reached here 1")
            return -1
        elif (self.data[row-1][column-1] != "e"):
            #print("reached here 2")
            return -1
        else:
            #print("reached here 3")
            self.data[row-1][column-1] = symbol
            return 1

    def checkWin(self):
        # Diagonals
        if (self.data[0][0] != "e" and self.data[0][0] == self.data[1][1] == self.data[2][2] ):
            return self.data[0][0]

        if (self.data[0][2] != "e" and self.data[0][2] == self.data[1][1] == self.data[2][0]):
            return self.data[0][2]

        anyEmpty = False
        for i in range(3):
            if (self.data[i][0] == self.data[i][1] == self.data[i][2] != "e"):
                return self.data[i][0]
            if (self.data[0][i] == self.data[1][i] == self.data[2][i] != "e"):
                return self.data[0][i]
            if ("e" in self.data[i]):
                anyEmpty = True

        if not anyEmpty:
            return "Tie"
        else:
            return "Continue"

    def setBoard(self, inputBoard):
        self.data = inputBoard