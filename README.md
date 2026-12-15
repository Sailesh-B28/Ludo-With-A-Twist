# Ludo With a Twist

Welcome to **Ludo With a Twist!** A Python-based board game inspired by traditional Ludo, with a few extra challenges along the way.

Race against the computer, dodge obstacles, use catapults to get ahead, and capture opposing tokens. The first to bring both tokens to the finish wins!

## Getting Started

### What you'll need

- Python 3.9 or newer downloaded
- A terminal or an editor such as Visual Studio Code
- All project files in the same folder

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

1. Press Enter to start.
2. Choose a letter to represent your tokens (any single letter except `C`, which belongs to the computer).
3. Press Enter to roll two dice.
4. Enter the number of the move you want to make.
5. Watch the computer take its turn automatically.
6. Keep playing until someone wins!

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

- If only one die can be used, the game may offer a single-token move.
- If no legal moves are available, your turn ends.
- Landing on an opponent's token outside a safe space sends it back home.
- You do not need an exact roll to reach the finish.

## Watch Out for Special Spaces!

| Special space | What happens? | Board locations |
| --- | --- | --- |
| Safety Space | Your token is protected from capture. | 1, 10, 20 |
| Catapult | Jump forward 4 spaces. | 5, 15, 25 |
| Obstacle | Move backward 4 spaces. | 8, 18, 28 |
| Skip Turn | Lose your next turn. | 12, 23 |
| Finish | Your token has completed the race. | 30 |

## Playing Against the Computer

The computer doesn't just pick a random move. It evaluates its available options and chooses the move with the highest score.

| Move characteristic | Points |
| --- | ---: |
| Winning the game | +1000 |
| Capturing an opponent | +100 |
| Landing on a safe space | +30 |
| Risk of capture | -30 |
| Skipping the next turn | -50 |
| Progress toward the finish | Sum of both resulting token positions |

This makes the computer a strategic opponent that prioritizes winning, capturing tokens, and staying safe.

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
| `Game.py` | Starts the game and manages turns, dice, winners, and statistics. |
| `Board.py` | Displays the board, tracks tokens, and handles moves and captures. |
| `Player.py` | Handles player input and move selection. |
| `Computer.py` | Scores possible moves and chooses the best one. |
| `Special_Spaces.py` | Defines the behavior of special spaces using inheritance and polymorphism. |
| `special_spaces.txt` | Stores the special-space locations. |
| `game_stats.txt` | Stores game results; created automatically after the first completed game. |

### Python concepts used

- Object-oriented programming, abstract classes, inheritance, and polymorphism
- Lists, dictionaries, sets, tuples, and list comprehensions
- Regular expressions and input validation
- Exception handling and file I/O
- F-strings and special methods such as `__str__()`

## Meet the Team

Developed as an INST326 group project at the University of Maryland.

- Sailesh Bhandaru
- Talha Ahmed
- Afnan Salahuddin
- Federico Lagman