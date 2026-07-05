# NIM Game

## Overview

A command-line implementation of the classic NIM game.

This is a command-line implementation of the classic mathematical game **NIM**.

In this version, a player competes against the computer by removing pieces from a pile. The player who takes the last piece wins. The computer uses a simple optimal strategy based on modular arithmetic.

## Features

- Single match mode
- Championship mode (best of 3 rounds)
- Computer strategy based on optimal moves
- Turn-based gameplay (user vs computer)
- Input validation for safe gameplay
- Score tracking in championship mode

## Technologies

- Python

## How the Game Works

Each turn, a player can remove between 1 and M pieces from a pile of N pieces.
The goal is to force the opponent into taking the last piece.
The computer uses a strategy based on the expression:
> N mod (M + 1) to decide whether it should start or respond defensively.

## Concepts Practiced

- Functions and modular programming
- Game loop design
- Conditional logic
- Input validation
- Basic algorithmic strategy
- State and flow control

## How to Run

```bash
python NIM_game_v3.py
```

## Learning Goals

- Building interactive terminal games
- Implementing simple automated decision-making
- Structuring game loops in Python
- Applying mathematical reasoning in gameplay