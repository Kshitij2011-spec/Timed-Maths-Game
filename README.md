# Timed Maths Game

A simple command-line game that tests your math skills under a time constraint.

## Installation

To run the Timed Maths Game, you'll need to have Python 3 installed on your system. You can download the latest version of Python from the official website: [https://www.python.org/downloads/](https://www.python.org/downloads/)

Once you have Python installed, you can run the game by executing the following command in your terminal or command prompt:

```
python timed_maths_game.py
```

## Usage

When you run the game, you'll be presented with a series of 10 math problems. Each problem will display an expression, and you'll need to enter the correct answer within the time limit.

The game will keep track of your accuracy and the total time it took you to complete the 10 problems. At the end, it will display your final score.

Here's an example of how the game might look:

```
Press Enter to start!
----------------------
Problem 1: 12 + 7 = 
✅ Correct!
Problem 2: 5 - 3 = 
❌ Wrong! The correct answer was 2
Problem 3: 8 * 4 = 
✅ Correct!
...
----------------------
Nice work! You finished in 45.23 seconds with an accuracy of 80%
```

## API

The `timed_maths_game.py` file contains the following functions:

- `q_generator()`: Generates a random math expression and its correct answer.
- `main()`: Runs the game loop, displaying the math problems and tracking the user's responses.

## Contributing

If you'd like to contribute to the Timed Maths Game, feel free to submit a pull request on the project's GitHub repository. Before submitting your changes, please make sure to run the tests and ensure that your code follows the project's coding style.

## License

This project is licensed under the [MIT License](LICENSE).

## Testing

To run the tests for the Timed Maths Game, you can use the built-in `unittest` module in Python. Create a new file called `test_timed_maths_game.py` and add your test cases. Then, run the tests using the following command:

```
python -m unittest test_timed_maths_game
```

Make sure all tests pass before submitting your changes.
