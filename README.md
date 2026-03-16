# 🎮 Game Glitch Investigator: The Impossible Guesser

## 🚨 The Situation

You asked an AI to build a simple "Number Guessing Game" using Streamlit.
It wrote the code, ran away, and now the game is unplayable. 

- You can't win.
- The hints lie to you.
- The secret number seems to have commitment issues.

## 🛠️ Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the broken app: `python -m streamlit run app.py`

## 🕵️‍♂️ Your Mission

1. **Play the game.** Open the "Developer Debug Info" tab in the app to see the secret number. Try to win.
2. **Find the State Bug.** Why does the secret number change every time you click "Submit"? Ask ChatGPT: *"How do I keep a variable from resetting in Streamlit when I click a button?"*
3. **Fix the Logic.** The hints ("Higher/Lower") are wrong. Fix them.
4. **Refactor & Test.** - Move the logic into `logic_utils.py`.
   - Run `pytest` in your terminal.
   - Keep fixing until all tests pass!

## 📝 Document Your Experience

**Describe the game's purpose.**

A number guessing game where you try to guess a secret number within a limited number of attempts. The sidebar lets you pick a difficulty that changes the range and attempt limit. Each guess gives you a hint to go higher or lower, and you get a score based on how fast you win.

**Detail which bugs you found.**
1. The `new game` button only reset `attempts` and `secret` but left `status` as `won`/`lost`, so the game blocked you from playing again
2. The app started with 1 attempt already counted before any guess was made
3. The hints were backwards — Too High said "Go HIGHER" and Too Low said "Go LOWER"
4. For inputs like `9` or `100`, hints were inconsistent because the secret was being cast to a string on even attempts, making comparisons lexicographic instead of numeric
5. Switching difficulty didn't reset the secret, attempts, or history — only the attempt limit display updated
6. The debug history panel didn't show the first guess because it rendered before the submit handler ran

**Explain what fixes you applied.**
1. Reset `status` and `history` in the new game handler
2. Changed `attempts` initialization from `1` to `0`
3. Swapped the hint messages in `check_guess`
4. Removed the even-attempt string cast of the secret in `app.py`
5. Added difficulty tracking in `session_state` to detect changes and reset game state; also fixed the hardcoded range display and new game secret range
6. Moved the debug panel below the submit handler and replaced the expander with a keyed checkbox so it stays open across reruns


## 📸 Demo

![Demo of the fixed game](./winning%20game.png)

## 🚀 Stretch Features

- [ ] [If you choose to complete Challenge 4, insert a screenshot of your Enhanced Game UI here]
