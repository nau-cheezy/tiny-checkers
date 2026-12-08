# tiny-checkers

A checkers (English draughts) engine in one file of standard-library Python,
under 4,096 bytes, for make.fun's "strongest checkers engine in 4 KB of Python".

## How it plays

- Board: three 36-bit integers (side to move, other side, kings). Square q sits
  at bit q+(q+4)//8, so a forward step is always a shift by 4 or 5 and the board
  is turned for the other side by reversing its bits.
- Search: iterative deepening negamax with a transposition table, history move
  ordering, a null-window search of later moves and a one-ply reduction of late
  quiet moves. At the horizon it goes on through every forced capture, so no
  leaf has a capture to make.
- The 40-ply no-capture draw is part of the search, and the evaluation fades
  toward a draw as that count grows.
- Evaluation: men 100, kings 130, advancement, centre, back rank, and a trade
  term for the side ahead.
- Budget: a fixed number of nodes a move (6,000 early in a game, 2,500 later
  and once the whole trial has searched five million nodes), never a clock,
  so a replay plays the same moves.

## Run

    MAKEFUN_ENV_URL=http://store:8080 python3 -P -s main.py

MIT licensed, see LICENSE.
