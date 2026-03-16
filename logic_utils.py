def get_range_for_difficulty(difficulty: str) -> tuple[int, int]:
    """Return the inclusive numeric range for a given difficulty level.

    Args:
        difficulty: One of "Easy", "Normal", or "Hard".

    Returns:
        A tuple (low, high) representing the inclusive bounds of the
        secret number range for that difficulty. Defaults to (1, 100)
        for any unrecognized difficulty string.

    Examples:
        >>> get_range_for_difficulty("Easy")
        (1, 20)
        >>> get_range_for_difficulty("Hard")
        (1, 50)
    """
    if difficulty == "Easy":
        return 1, 20
    if difficulty == "Normal":
        return 1, 100
    if difficulty == "Hard":
        return 1, 50
    return 1, 100


def parse_guess(raw: str) -> tuple[bool, int | None, str | None]:
    """Parse raw text input from the user into an integer guess.

    Accepts whole numbers and decimal strings (e.g. "7.0" is treated as 7).
    Rejects empty input, None, and non-numeric strings.

    Args:
        raw: The raw string value from the Streamlit text input widget.

    Returns:
        A 3-tuple ``(ok, guess_int, error_message)`` where:
        - ``ok`` (bool): True if parsing succeeded, False otherwise.
        - ``guess_int`` (int | None): The parsed integer on success, None on failure.
        - ``error_message`` (str | None): Human-readable error on failure,
          None on success.

    Examples:
        >>> parse_guess("42")
        (True, 42, None)
        >>> parse_guess("3.7")
        (True, 3, None)
        >>> parse_guess("")
        (False, None, 'Enter a guess.')
        >>> parse_guess("abc")
        (False, None, 'That is not a number.')
    """
    if raw is None:
        return False, None, "Enter a guess."

    if raw == "":
        return False, None, "Enter a guess."

    try:
        if "." in raw:
            value = int(float(raw))
        else:
            value = int(raw)
    except Exception:
        return False, None, "That is not a number."

    return True, value, None


def check_guess(guess: int, secret: int) -> tuple[str, str]:
    """Compare a player's guess to the secret number and return a result.

    Both ``guess`` and ``secret`` should be integers. A TypeError fallback
    handles mixed types by converting to strings, but callers should ensure
    both values are int to guarantee correct numeric comparison.

    Args:
        guess: The player's guessed value (expected int).
        secret: The secret number the player is trying to find (expected int).

    Returns:
        A 2-tuple ``(outcome, message)`` where:
        - ``outcome`` (str): One of ``"Win"``, ``"Too High"``, or ``"Too Low"``.
        - ``message`` (str): A user-facing hint string corresponding to
          the outcome.

    Examples:
        >>> check_guess(50, 50)
        ('Win', '🎉 Correct!')
        >>> check_guess(60, 50)
        ('Too High', '📉 Go LOWER!')
        >>> check_guess(40, 50)
        ('Too Low', '📈 Go HIGHER!')
    """
    if guess == secret:
        return "Win", "🎉 Correct!"

    try:
        if guess > secret:
            return "Too High", "📉 Go LOWER!"
        else:
            return "Too Low", "📈 Go HIGHER!"
    except TypeError:
        g = str(guess)
        if g == secret:
            return "Win", "🎉 Correct!"
        if g > secret:
            return "Too High", "📉 Go LOWER!"
        return "Too Low", "📈 Go HIGHER!"


def update_score(current_score: int, outcome: str, attempt_number: int) -> int:
    """Calculate and return an updated score based on the latest guess outcome.

    Scoring rules:
    - **Win**: Awards ``max(100 - 10 * (attempt_number + 1), 10)`` points.
      Rewards faster wins; minimum payout is 10 points.
    - **Too High**: Awards +5 points on even attempts, deducts 5 on odd
      attempts.
    - **Too Low**: Always deducts 5 points.
    - Any other outcome leaves the score unchanged.

    Args:
        current_score: The player's score before this guess.
        outcome: The result string from ``check_guess`` — one of
            ``"Win"``, ``"Too High"``, or ``"Too Low"``.
        attempt_number: The 1-based count of guesses made so far (including
            the current guess).

    Returns:
        The updated integer score after applying the outcome's point change.

    Examples:
        >>> update_score(0, "Win", 1)
        80
        >>> update_score(50, "Too High", 2)
        55
        >>> update_score(50, "Too Low", 3)
        45
    """
    if outcome == "Win":
        points = 100 - 10 * (attempt_number + 1)
        if points < 10:
            points = 10
        return current_score + points

    if outcome == "Too High":
        if attempt_number % 2 == 0:
            return current_score + 5
        return current_score - 5

    if outcome == "Too Low":
        return current_score - 5

    return current_score
