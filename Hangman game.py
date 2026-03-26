import random
import tkinter as tk
from PIL import Image, ImageTk
import json
import os

# Path to the JSON file to store the current level
save_file = "hangman_save.json"
notes_file = "word_notes.txt"


# Load the current level from a file, or start at level 1 if the file doesn't exist
def load_level():
    if os.path.exists(save_file):
        with open(save_file, "r") as f:
            data = json.load(f)
            return data.get("current_level", 1), data.get("used_words", [])
    else:
        return 1, []


# Save the current level and used words to a file
def save_level(level, used_words):
    with open(save_file, "w") as f:
        json.dump({"current_level": level, "used_words": used_words}, f)


# Load word hints from the notes file
def load_notes():
    word_notes = {}
    with open(notes_file, "r") as f:
        for line in f:
            word, note = line.strip().split(':')
            word_notes[word.strip().upper()] = note.strip()
    return word_notes


def guess_letter(event):
    global t_c, g_w, word, game_over, wrong_guesses

    if game_over:
        return

    letter = event.char.upper()

    # Check if the letter is a valid guess (alphabetic and not already guessed)
    if not letter.isalpha() or letter in g_w or letter in wrong_guesses:
        return

    if letter in word:
        new_g_w = list(g_w)
        for i in range(len(word)):
            if word[i] == letter:
                new_g_w[i] = letter
        g_w = "".join(new_g_w)
        label_word.config(text=g_w)
        if g_w == word:
            display_end_game("won")
    else:
        wrong_guesses.append(letter)
        label_wrong.config(text="Wrong Guesses: " + " ".join(wrong_guesses))
        t_c -= 1
        label_chances.config(text=f"Remaining Chances: {t_c}")
        if t_c == 0:
            display_end_game("lost")


def display_end_game(result):
    global game_over, background_label, current_level, used_words

    game_over = True

    if result == "won":
        label_result.config(text="Congratulations! You Won!", fg="green")
        label_wrong.config(text="", bg="black")
        label_word.config(bg="white", fg="Green")
        level_label.config(bg="white")
        label_chances.config(text="", bg="white")
        note_label.config(text="", bg="white")
        label.config(bg="white")
        bg_image = Image.open("win.png")
        next_level_button.place(relx=0.4, rely=0.7, anchor="center")
    else:
        label_result.config(text=f"Game Over. The word was {word}.", fg="red")
        label_wrong.config(text="", bg="black")
        label_word.config(fg="red")
        label_chances.config(text="", bg="black")
        note_label.config(text="", bg="#e4e4e4")
        bg_image = Image.open("lost.png")
        try_again_button.place(relx=0.4, rely=0.7, anchor="center")

    bg_image = bg_image.resize((root.winfo_screenwidth(), root.winfo_screenheight()), Image.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg_image)
    background_label.config(image=bg_photo)
    background_label.image = bg_photo

    quit_button.place(relx=0.6, rely=0.7, anchor="center")

    if result == "won":
        current_level += 1
        save_level(current_level, used_words)
    else:
        save_level(current_level, used_words)


def use_hint():
    global hint_used, word, g_w, game_over

    if hint_used or game_over:
        return

    hint_used = True
    for i, letter in enumerate(word):
        if g_w[i] == "_":
            g_w = g_w[:i] + letter + g_w[i + 1:]
            label_word.config(text=g_w)
            break

    hint_button.config(state="disabled")

    # If the hint completes the word
    if g_w == word:
        display_end_game("won")


def reset_game():
    global word, t_c, g_w, game_over, hint_used, wrong_guesses, background_label, current_level, used_words

    if len(used_words) == len(words):
        label_result.config(text="No more words available!", fg="red")
        return

    word = random.choice([w for w in words if w.upper() not in used_words]).upper()
    used_words.append(word)
    t_c = 8
    g_w = "_" * len(word)
    game_over = False
    wrong_guesses = []
    hint_used = False

    label_word.config(text=g_w, bg='#e4e4e4', fg="black")
    label_chances.config(text=f"Remaining Chances: {t_c}", bg="#e4e4e4")
    label_wrong.config(text="Wrong Guesses: ", bg="#e4e4e4")
    label_result.config(text="", bg="#e4e4e4")
    hint_button.config(state="normal")
    level_label.config(bg="#e4e4e4")
    label.config(bg="#e4e4e4")
    note_label.config(text=word_notes.get(word, "No hint available"), bg="gray")  # Display the hint

    # Reset to the original background image
    bg_image = Image.open("pic.png")  # Replace with your original background image
    bg_image = bg_image.resize((root.winfo_screenwidth(), root.winfo_screenheight()), Image.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg_image)
    background_label.config(image=bg_photo)
    background_label.image = bg_photo  # Keep a reference to avoid garbage collection

    # Hide Play Again, Next Level, and Quit buttons
    try_again_button.place_forget()
    next_level_button.place_forget()
    quit_button.place_forget()

    level_label.config(text=f"Level: {current_level}")


def next_level():
    reset_game()


def quit_game():
    save_level(current_level, used_words)
    root.destroy()


# Load the current level and used words
current_level, used_words = load_level()

# Load the word notes
word_notes = load_notes()

root = tk.Tk()
root.geometry("1600x900")
root.title("Hangman Game")


# Load the background image using PIL
background_image = Image.open("pic.png")  # Use the correct path to your original background image
background_image = background_image.resize((root.winfo_screenwidth(), root.winfo_screenheight()), Image.LANCZOS)
background_photo = ImageTk.PhotoImage(background_image)
background_label = tk.Label(root, image=background_photo)
background_label.place(relwidth=1, relheight=1)

# Level label
level_label = tk.Label(root, text=f"Level: {current_level}", bg="#e4e4e4",
                       fg="green", font=("Comic Sans MS", 24, 'bold'))
level_label.place(relx=0.05, rely=0.05, anchor="nw")

label = tk.Label(root, text="Hangman Game", bg="#e4e4e4", fg="orangered", font=("Stencil", 60))
label.place(relx=0.5, rely=0.1, anchor="center")

# Load words from file
with open("words.txt", "r") as f:
    data = f.readline()
    words = data.split()

# Initialize game state
word = random.choice([w for w in words if w.upper() not in used_words]).upper()
used_words.append(word)
t_c = 8
g_w = "_" * len(word)
game_over = False
hint_used = False
wrong_guesses = []

# Display the word to guess
label_word = tk.Label(root, text=g_w, font=("Stencil", 50), bg="#e4e4e4", fg="black")
label_word.place(relx=0.5, rely=0.25, anchor="center")

# Display remaining chances
label_chances = tk.Label(root, text=f"Remaining Chances: {t_c}", font=("Stencil", 24), bg="#e4e4e4", fg="black")
label_chances.place(relx=0.5, rely=0.35, anchor="center")

# Display wrong guesses
label_wrong = tk.Label(root, text="Wrong Guesses: ", font=("Stencil", 24), bg="#e4e4e4", fg="orangered")
label_wrong.place(relx=0.5, rely=0.45, anchor="center")

# Display game result
label_result = tk.Label(root, text="", font=("Stencil", 30), bg="#e4e4e4")
label_result.place(relx=0.5, rely=0.55, anchor="center")

# Display the note related to the word
note_label = tk.Label(root, text=word_notes.get(word, "No hint available"), font=("Bahnschrift Condensed", 20)
                      , bg="grey", fg="white")
note_label.place(relx=0.8, rely=0.35, anchor="center")

# Hint button
hint_image = Image.open("hint.png")
hint_image = hint_image.resize((50, 50), Image.LANCZOS)
hint_photo = ImageTk.PhotoImage(hint_image)
hint_button = tk.Button(root, image=hint_photo, command=use_hint)
hint_button.place(relx=0.1, rely=0.9, anchor="center")

# Play Again, Next Level, and Quit buttons (initially hidden)
try_again_img = Image.open("try_again.png").resize((100, 60), Image.LANCZOS)
try_again_photo = ImageTk.PhotoImage(try_again_img)
try_again_button = tk.Button(root, image=try_again_photo, bg="yellow", command=reset_game)

next_level_img = Image.open("next_level.png").resize((100, 60), Image.LANCZOS)
next_level_photo = ImageTk.PhotoImage(next_level_img)
next_level_button = tk.Button(root, image=next_level_photo, bg="light green", command=next_level)

quit_img = Image.open("quit.png").resize((100, 60), Image.LANCZOS)
quit_photo = ImageTk.PhotoImage(quit_img)
quit_button = tk.Button(root, image=quit_photo, bg="red", command=quit_game)

root.bind("<Key>", guess_letter)

root.mainloop()

