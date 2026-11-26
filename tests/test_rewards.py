from state import start
from rewards import reward
from test_rules import make


def test_game_in_progress_is_zero():
    assert reward(start((2, 5))) == 0


def test_tiger_win_is_plus_one():
    assert reward(make(tigers=(0,), captured=6)) == 1


def test_goat_win_is_minus_one():
    assert reward(make(tigers=(1,), goats=(2, 7, 3, 13))) == -1
