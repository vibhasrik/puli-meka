from state import Piece
from rules import winner

# +1 tigers won, -1 goats won, 0 game not over yet (tiger's pov)
# reward when game ends because evaluate is a guess and this is for sure
# model will learn based on these results
def reward(s):
    w = winner(s)
    if w == Piece.TIGER:
        return 1.0
    if w == Piece.GOAT:
        return -1.0
    return 0.0
