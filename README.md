<div align="center">

# Timed Maths Game

**A ten-question terminal arithmetic challenge that measures accuracy and completion time.**

![Python](https://img.shields.io/badge/Python-CLI-3776AB?style=flat-square&logo=python&logoColor=white) ![Status](https://img.shields.io/badge/Project-Learning%20exercise-64748b?style=flat-square)

</div>

## What it demonstrates

- Random generation of addition, subtraction and multiplication problems.
- Ten-question game loop with response checking.
- Time measurement and final accuracy calculation.
- Separation of problem generation through `q_generator()`.

The timer measures the complete session; there is no enforced per-question deadline.

## Run

```bash
git clone https://github.com/Kshitij2011-spec/Timed-Maths-Game.git
cd Timed-Maths-Game
python timed_maths_game.py
```

Python 3 only.

## Example output (illustrative)

```text
Problem 1: 12 + 7 = 19
Correct!
...
Nice work! You finished in 45.23 seconds with an accuracy of 80%.
```

## Engineering notes

[timed_maths_game.py](timed_maths_game.py) uses generated arithmetic expressions with `eval`. The generated operands and operators are controlled by the program; a better exercise would replace `eval` with an explicit operator mapping. Automated tests are not currently documented.
