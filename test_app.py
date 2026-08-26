import pytest
import chess
from app import HeuristicEngine

def test_calculate_material_balance_initial_board():
    board = chess.Board()
    balance = HeuristicEngine.calculate_material_balance(board)

    # 8 pawns (1), 2 knights (3), 2 bishops (3.25), 2 rooks (5), 1 queen (9), 1 king (0)
    # Total = 8*1 + 2*3 + 2*3.25 + 2*5 + 9 + 0 = 8 + 6 + 6.5 + 10 + 9 = 39.5
    assert balance["white_material"] == 39.5
    assert balance["black_material"] == 39.5
    assert balance["net_difference"] == 0.0

def test_calculate_material_balance_empty_board():
    board = chess.Board(None)
    balance = HeuristicEngine.calculate_material_balance(board)

    assert balance["white_material"] == 0.0
    assert balance["black_material"] == 0.0
    assert balance["net_difference"] == 0.0

def test_calculate_material_balance_unbalanced():
    # Set up a board where white has a Queen (9.0) and black has a Rook (5.0)
    board = chess.Board(None)
    board.set_piece_at(chess.E4, chess.Piece(chess.QUEEN, chess.WHITE))
    board.set_piece_at(chess.E5, chess.Piece(chess.ROOK, chess.BLACK))

    balance = HeuristicEngine.calculate_material_balance(board)

    assert balance["white_material"] == 9.0
    assert balance["black_material"] == 5.0
    assert balance["net_difference"] == 4.0

def test_calculate_material_balance_only_kings():
    # Set up a board with only kings (kings are worth 0.0)
    board = chess.Board(None)
    board.set_piece_at(chess.E1, chess.Piece(chess.KING, chess.WHITE))
    board.set_piece_at(chess.E8, chess.Piece(chess.KING, chess.BLACK))

    balance = HeuristicEngine.calculate_material_balance(board)

    assert balance["white_material"] == 0.0
    assert balance["black_material"] == 0.0
    assert balance["net_difference"] == 0.0
