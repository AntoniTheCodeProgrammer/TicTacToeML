# TicTacToeML

A tic-tac-toe bot that learns by playing against itself. No ML libraries, just a Python dictionary.

## How it works

- The bot stores a score (0 to 1) for every board position in a dictionary. Unknown positions start at 0.5.
- It picks the move that leads to the best-scored board, choosing randomly between ties.
- During training, 10% of moves are random so the bot keeps exploring.
- After each game, every position the players went through is nudged toward 1 (win), 0.5 (draw) or 0 (loss):

```python
x = x + (target - x) * 0.1
```

- Learned scores are saved to `bot_data.json`.

## Files

| File | Purpose |
|---|---|
| `game.py` | Game rules: board, moves, win and draw checks |
| `bot.py` | The bot: training, move selection, saving and loading |
| `match.py` | Play against the trained bot in the terminal |

## Usage

Train the bot (self-play, saves `bot_data.json`):

```
python bot.py
```

Play against it:

```
python match.py
```

Choose X or O, then enter a board position from 1 to 9:

```
1 | 2 | 3
4 | 5 | 6
7 | 8 | 9
```