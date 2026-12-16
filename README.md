# Ludo With a Twist

Welcome to **Ludo With a Twist!** A Python-based board game inspired by traditional Ludo, with a few extra challenges along the way.

Race against the computer, dodge obstacles, use catapults to get ahead, and capture opposing tokens. The first to bring both tokens to the finish wins!

## Submission Quick Guide

### Setup and launch

Use Python 3.9 or newer. The game uses only standard-library modules (`random`, `re`, and `abc`), no additional libraries are required. Pytest is optional for running tests. See [Getting Started](#getting-started) for setup. From the project folder, launch with:

```bash
python Game.py
```

### Gameplay walkthrough

Press Enter to start, choose `P` as your token letter, and press Enter to roll. For example, if you roll 3 and 3 while both tokens are home, select a combine move to bring one token to space 1. The computer then rolls and selects its own move automatically. Continue alternating turns until both tokens on one side reach space 30. For example, if your tokens are at 30 and 29 and you roll 2 and 3, combining the dice on the second token reaches 30, ends the game, announces the winner, and updates `game_stats.txt`. Dice outcomes are illustrative, not guaranteed.

### Core capabilities from the project proposal

| Capability | How to observe it |
| --- | --- |
| Human versus computer | Start a game and observe alternating turns |
| Two dice, combined or split | With both tokens active, inspect the numbered move menu |
| Home-base entry and 30-space track | Roll a 6 or a combined 6 to enter space 1; advance both tokens to 30 |
| Special spaces | Land on the spaces listed in [Special Spaces](#special-spaces). Observe movement, protection or skipped turns |
| Capturing tokens | Land on an opponent on a non-safe active space and observe its return to home |
| Computer decision-making | Observe the computer's selected move after its dice roll |
| Persistent results | Finish a game, inspect `game_stats.txt`, and finish another game to see cumulative totals |

### Significant original algorithm

`Computer.py`: `Computer.computer_move_logic()` retrieves legal moves and calls `computer_token_selection()`, which selects the highest scoring move using `evaluate_move()`. `Board.py` generates and simulates candidate moves without changing the actual board. This approach lets the computer prioritize winning, captures, safety and progress instead of choosing randomly.

Example: suppose the computer is at positions 5 and 10, the opponent is at 16 and home, and the computer rolls 2 and 4. Two possible combined moves are:

- Move token 1 to 11: resulting positions `[11, 10]`, progress score 21.
- Move token 2 to 16: resulting positions `[5, 16]`, progress score 21 plus 100 for capturing the opponent, for a total of 121.

The second candidate scores higher. The algorithm compares these and all other legal candidates before choosing. See [Playing Against the Computer](#playing-against-the-computer) for the scoring weights.

### Attribution and testing evidence

- Attribution record: Check ([Contributions.csv](https://github.com/Sailesh-B28/Ludo-With-A-Twist/blob/main/Contributions.csv))
- Testing: `test_board.py` contains Board tests; `test_computer.py` contains computer tests (shown in teammate screenshots). Place both in the project folder and run `python -m pytest -v` after installing pytest with `python -m pip install pytest` if needed.
- Manual testing: We tested token movement, Catapult and Obstacle spaces, bracketed tokens, and the snake-shaped board layout. We also manually placed all four tokens on the same space to check that the board automatically adjusts its spacing and remains aligned.

### Known limitations

See [Current Limitations](#current-limitations) for the known limitations of our game

## Getting Started

### What you'll need

- Python 3.9 or newer
- A terminal or an editor such as Visual Studio Code
- All project files in the same folder

No additional Python packages are required

### Start the game

1. Download this repository using **Code > Download ZIP** on GitHub and extract it, or clone it using:

   ```bash
   git clone https://github.com/Sailesh-B28/Ludo-With-A-Twist.git
   ```

2. Open the extracted project folder in your terminal or VS Code. If you cloned the repository, run:

   ```bash
   cd Ludo-With-A-Twist
   ```

3. Run the game:

   ```bash
   python Game.py
   ```

## How to Play

Your goal is to get both of your tokens to space **30** before the computer does.

1. Press Enter to start
2. Choose a letter to represent your tokens (any single letter except `C`, which belongs to the computer)
3. Press Enter to roll two dice
4. Enter the number of the move you want to make
5. Watch the computer take its turn automatically
6. Keep playing until someone wins!

The game uses a snake-shaped board with 30 spaces arranged in five rows of six. The board updates after each turn to display the current positions of the player and computer tokens.  

Tokens are enclosed in square brackets, such as [P1] and [C1], to make them easier to identify. The board automatically adjusts its spacing when multiple tokens occupy the same space. Special spaces are abbreviated, and a legend is displayed underneath the board to explain what each abbreviation means.

### Understanding your moves

Both sides start with two tokens at home base (space 0). To bring a token onto space 1, you need a single die showing 6 or two dice that add up to 6.

Once your tokens are on the board, you can combine your dice to move one token or split them between two tokens. For example, if you roll a **3 and a 4**, and both tokens are active, you may see options such as:

```text
Available moves:
1. Combine (3+4=7) on Token 1
2. Combine (3+4=7) on Token 2
3. Split: Token 1 moves 3, Token 2 moves 4
4. Split: Token 2 moves 3, Token 1 moves 4
```

Enter the number corresponding to your preferred move. The actual options depend on your token positions.

- If only one die can be used, the game may offer a single-token move
- If no legal moves are available, your turn ends
- Landing on an opponent's token outside a safe space sends it back home
- You do not need an exact roll to reach the finish

## Special Spaces

| Special space | What happens? | Board locations |
| --- | --- | --- |
| Safety Space | Your token is protected from capture | 1, 10, 20 |
| Catapult | Jump forward 4 spaces | 5, 15, 25 |
| Obstacle | Move backward 4 spaces | 8, 18, 28 |
| Skip Turn | Lose your next turn | 12, 23 |
| Finish | Your token has completed the race | 30 |

## Playing Against the Computer

The computer doesn't just pick a random move. It evaluates its available options and chooses the move with the highest score

| Move characteristic | Points |
| --- | ---: |
| Winning the game | +1000 |
| Capturing an opponent | +100 |
| Landing on a safe space | +30 |
| Risk of capture | -30 |
| Skipping the next turn | -50 |
| Progress toward the finish | Sum of both resulting token positions |

This makes the computer a strategic opponent that prioritizes winning, capturing tokens, and staying safe

## Track Your Wins

At the end of each game, your cumulative statistics are displayed. For example:

```text
*** GAME STATISTICS ***
Player Wins: 3
Computer Wins: 2
Total Games Played: 5
```

Results are automatically saved in `game_stats.txt`, so your wins carry over between games. To reset your statistics, delete this file when the game is not running.

## Behind the Game

The project is written entirely in Python and uses object-oriented programming to separate the different parts of the game.

| File | Purpose |
| --- | --- |
| `Game.py` | Starts the game and manages turns, dice, winners, and statistics |
| `Board.py` | Displays the board, tracks tokens, and handles moves and captures |
| `Player.py` | Handles player input and move selection |
| `Computer.py` | Scores possible moves and chooses the best one |
| `Special_Spaces.py` | Defines the behavior of special spaces using inheritance and polymorphism |
| `special_spaces.txt` | Stores the special-space locations |
| `game_stats.txt` | Stores game results; created automatically after the first completed game |

### Python concepts used

- Object-oriented programming, abstract classes, inheritance, and polymorphism
- Lists, dictionaries, sets, tuples, and list comprehensions
- Regular expressions and input validation
- Exception handling and file I/O
- F-strings and special methods such as `__str__()`
- Conditional expressions
- Optional parameters and keyword arguments

## Current Limitations

- The game is played in the terminal rather than a graphical window
- Only single-player gameplay against the computer is supported
- The computer evaluates its current moves rather than planning several turns ahead
- The game must be launched from the project folder to locate its data files using the default paths
- The game is best played with an expanded terminal window. Smaller terminal windows may cause the board to wrap onto multiple lines. Expanding the terminal or decreasing the font size can help the board display properly.

## Meet the Team

Developed as an INST326 group project at the University of Maryland

- Sailesh Bhandaru
- Afnan Salahuddin
- Talha Ahmed
- Federico Lagman

Thanks for playing Ludo With a Twist!