# Hang-Man-Game

A graphical user interface (GUI) based version of the classic Hangman word-guessing game, developed entirely in Python. 

## 🚀 Features

Based on the project files, this game includes:
* **Graphical Interface:** Uses custom image assets for game states (e.g., winning, losing, trying again, and hints).
* **Save/Load Functionality:** Tracks player progress or game states using a JSON save file (`hangman_save.json`).
* **Custom Word Banks:** Reads playable words and hints from local text files (`words.txt` and `word_notes.txt`).
* **Level Progression:** Includes functionality to advance to the next level upon successfully guessing the word.

## 📁 Project Structure

* `Hangman game.py`: The main Python script to run the game.
* `words.txt`: The repository of words used for the guessing game.
* `word_notes.txt`: Contains hints or additional notes corresponding to the game's words.
* `hangman_save.json`: Stores saved game data or player progress.
* `*.png` (`win.png`, `lost.png`, `hint.png`, etc.): Image assets used to build the visual interface and buttons.

## 🛠️ Getting Started

### Prerequisites
* Python 3.x installed on your computer.
* (Optional) Any specific GUI libraries used in your code, such as `Tkinter` or `Pygame` (installable via pip).

### How to Run
1. Clone this repository to your local machine:
   ```bash
   git clone [https://github.com/farhansyedAli/Hang-Man-Game.git](https://github.com/farhansyedAli/Hang-Man-Game.git)

2. Navigate to the downloaded project directory:
   ```Bash
   cd Hang-Man-Game
3. Run the main game file:
   ```Bash
   python "Hangman game.py"
### 👤 Author
Syed Farhan Ali Shah - @farhansyedAli
