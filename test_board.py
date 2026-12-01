import unittest
from board import Board

class TestBoard(unittest.TestCase):
    # Place X/O
    def test_placeXO_same_position(self):
        board = Board()
        row, column = 1, 1
        board.placeXO("X", row, column)
        value = board.placeXO("O", row, column)

        self.assertEqual(value, -1)

    def test_placeXO_empty(self):
        board = Board()
        row, column = 1, 1
        value = board.placeXO("X", row, column)
        self.assertEqual(board.data, [ ["X", "e", "e"] , ["e","e","e"], ["e","e","e"]])
        self.assertEqual(value, 1)

    def test_placeXO_out_of_bounds(self):
        board = Board()
        row, column = 4, 1
        value = board.placeXO("O", row, column)
        self.assertEqual(value, -1)

    # Win conditions
    def test_winCond_topRowX(self):
        board = Board()
        board.setBoard([ ["X", "X", "X"] , ["e","e","e"], ["e","e","e"]])
        value = board.checkWin()
        self.assertEqual(value, "X")
        
        board.setBoard([ ["O", "O", "O"] , ["e","e","e"], ["e","e","e"]])
        value = board.checkWin()
        self.assertEqual(value, "O")

    def test_winCond_middleRowX(self):
        board = Board()
        board.setBoard([ ["e","e","e"], ["X", "X", "X"] ,  ["e","e","e"]])
        value = board.checkWin()
        self.assertEqual(value, "X")
                
        board.setBoard([ ["e","e","e"], ["O", "O", "O"], ["e","e","e"] ])
        value = board.checkWin()
        self.assertEqual(value, "O")
        
    def test_winCond_bottomRowX(self):
        board = Board()
        board.setBoard([  ["e","e","e"], ["e","e","e"], ["X", "X", "X"]])
        value = board.checkWin()
        self.assertEqual(value, "X")
                
        board.setBoard([ ["e","e","e"], ["e","e","e"], ["O", "O", "O"] ])
        value = board.checkWin()
        self.assertEqual(value, "O")

    def test_winCond_columnOne_O(self):
        board = Board()
        board.setBoard([  ["O","e","e"], ["O","e","e"], ["O", "e", "e"]])
        value = board.checkWin()
        self.assertEqual(value, "O")
        
    def test_winCond_columnTwo_O(self):
        board = Board()
        board.setBoard([  ["e","O","e"], ["e","O","e"], ["e", "O", "e"]])
        value = board.checkWin()
        self.assertEqual(value, "O")

    def test_winCond_columnThree_O(self):
        board = Board()
        board.setBoard([  ["e","e","O"], ["e","e","O"], ["e", "e", "O"]])
        value = board.checkWin()
        self.assertEqual(value, "O")

    def test_winCond_diagonals(self):
        board = Board()
        board.setBoard([  ["e","e","O"], ["e","O","e"], ["O", "e", "e"]])
        value = board.checkWin()
        self.assertEqual(value, "O")

        board.setBoard([  ["X","e","e"], ["e","X","e"], ["e", "e", "X"]])
        value = board.checkWin()
        self.assertEqual(value, "X")

    def test_tieGame(self):
        board = Board()
        board.setBoard([["O","X","O"],["O","X","X"],["X","O","X"]])
        value = board.checkWin()
        self.assertEqual(value, "Tie")

    def test_continueGame(self):
        self.assertFalse(True)