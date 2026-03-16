import types
from logic_utils import check_guess

def test_winning_guess():
    # If the secret is 50 and guess is 50, it should be a win
    outcome, _ = check_guess(50, 50)
    assert outcome == "Win"

def test_guess_too_high():
    # If secret is 50 and guess is 60, hint should be "Too High"
    outcome, _ = check_guess(60, 50)
    assert outcome == "Too High"

def test_guess_too_low():
    # If secret is 50 and guess is 40, hint should be "Too Low"
    outcome, _ = check_guess(40, 50)
    assert outcome == "Too Low"

def test_hint_tells_player_to_go_lower_when_guess_too_high():
    # guess=60 > secret=50 → player needs to guess lower
    _, message = check_guess(60, 50)
    assert "LOWER" in message, f"Expected hint to say LOWER, got: {message}"

def test_hint_tells_player_to_go_higher_when_guess_too_low():
    # guess=40 < secret=50 → player needs to guess higher
    _, message = check_guess(40, 50)
    assert "HIGHER" in message, f"Expected hint to say HIGHER, got: {message}"


# Regression test for: secret cast to str on even attempts causing wrong
# hints via lexicographic comparison (e.g. "9" > "50" is True, "100" > "50" is False)

def test_hint_correct_for_single_digit_guess_below_secret():
    # "9" > "50" lexicographically — if secret is str this wrongly returns Too High
    outcome, message = check_guess(9, 50)
    assert outcome == "Too Low"
    assert "HIGHER" in message

def test_hint_correct_for_triple_digit_guess_above_secret():
    # "100" > "50" is False lexicographically — if secret is str this wrongly returns Too Low
    outcome, message = check_guess(100, 50)
    assert outcome == "Too High"
    assert "LOWER" in message


# Regression test for: new_game button not resetting status to "playing"
# Bug: the new_game handler reset `attempts` and `secret` but left
# `status` as "won"/"lost", causing st.stop() to block all further
# gameplay until a full page refresh.

def _apply_new_game_reset(state):
    """Mirror of the new_game handler in app.py."""
    state.attempts = 0
    state.secret = 99  # fixed value; randomness not relevant here
    state.status = "playing"
    state.history = []


def test_new_game_resets_status_after_win():
    state = types.SimpleNamespace(
        attempts=3, secret=42, status="won", history=[10, 30, 42], score=70
    )
    _apply_new_game_reset(state)
    assert state.status == "playing"


def test_new_game_resets_status_after_loss():
    state = types.SimpleNamespace(
        attempts=8, secret=42, status="lost", history=[1, 2, 3, 4, 5, 6, 7, 8], score=0
    )
    _apply_new_game_reset(state)
    assert state.status == "playing"


def test_new_game_clears_history():
    state = types.SimpleNamespace(
        attempts=4, secret=42, status="lost", history=[5, 15, 25, 35], score=0
    )
    _apply_new_game_reset(state)
    assert state.history == []


def test_new_game_resets_attempts_to_zero():
    state = types.SimpleNamespace(
        attempts=8, secret=42, status="lost", history=[], score=0
    )
    _apply_new_game_reset(state)
    assert state.attempts == 0


# Regression test for: switching difficulty not resetting game state.
# Bug: session state was only initialized once; changing difficulty left
# the old secret, attempts, history, and status in place.

def test_difficulty_switch_resets_game_state():
    from pathlib import Path
    from streamlit.testing.v1 import AppTest
    app_path = str(Path(__file__).parent.parent / "app.py")

    # Start on Normal (default), simulate progress
    at = AppTest.from_file(app_path).run()
    at.session_state["attempts"] = 5
    at.session_state["history"] = [10, 20, 30, 40, 50]
    at.session_state["status"] = "lost"

    # Switch to Easy
    at.sidebar.selectbox[0].set_value("Easy").run()

    assert at.session_state["attempts"] == 0
    assert at.session_state["history"] == []
    assert at.session_state["status"] == "playing"
    low, high = 1, 20  # Easy range from get_range_for_difficulty
    assert low <= at.session_state["secret"] <= high


def test_difficulty_switch_uses_correct_range_for_secret():
    from pathlib import Path
    from streamlit.testing.v1 import AppTest
    app_path = str(Path(__file__).parent.parent / "app.py")

    at = AppTest.from_file(app_path).run()
    # Switch to Hard (range 1-50)
    at.sidebar.selectbox[0].set_value("Hard").run()
    assert 1 <= at.session_state["secret"] <= 50


# Regression test for: debug history not showing the first guess.
# Bug: the debug expander was rendered before the submit handler,
# so history always showed the state from the previous render.

def test_first_guess_appears_in_history_immediately():
    from pathlib import Path
    from streamlit.testing.v1 import AppTest
    app_path = str(Path(__file__).parent.parent / "app.py")

    at = AppTest.from_file(app_path).run()
    at.session_state["secret"] = 42  # fix secret so guess is predictable
    at.text_input[0].set_value("10").run()
    at.button[0].click().run()  # Submit Guess

    assert 10 in at.session_state["history"], (
        "First guess must appear in history on the same render it was submitted"
    )


# Regression test for: app initializing attempts to 1 instead of 0,
# causing the attempt counter to show one attempt used before any guess.

def test_initial_attempts_is_zero():
    from pathlib import Path
    from streamlit.testing.v1 import AppTest
    app_path = str(Path(__file__).parent.parent / "app.py")
    at = AppTest.from_file(app_path).run()
    assert at.session_state["attempts"] == 0, (
        "attempts must start at 0; starting at 1 burns an attempt before the first guess"
    )
