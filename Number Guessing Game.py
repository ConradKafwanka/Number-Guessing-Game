import tkinter as tk
import random

class NumberGuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Guessing Game")
        self.root.geometry("400x300")

        # Generate random number
        self.secret_number = random.randint(1, 100)
        self.attempts = 0

        # Title label
        self.title_label = tk.Label(root, text="Guess the Number (1-100)", font=("Arial", 16))
        self.title_label.pack(pady=20)

        # Instruction label
        self.instruction_label = tk.Label(root, text="Enter your guess:")
        self.instruction_label.pack()

        # Entry for guess
        self.guess_entry = tk.Entry(root, font=("Arial", 14))
        self.guess_entry.pack(pady=10)

        # Guess button
        self.guess_button = tk.Button(root, text="Guess", command=self.check_guess)
        self.guess_button.pack()

        # Feedback label
        self.feedback_label = tk.Label(root, text="", font=("Arial", 12))
        self.feedback_label.pack(pady=20)

        # Reset button
        self.reset_button = tk.Button(root, text="New Game", command=self.reset_game)
        self.reset_button.pack()

    def check_guess(self):
        try:
            guess = int(self.guess_entry.get())
            self.attempts += 1

            if guess < self.secret_number:
                self.feedback_label.config(text=f"Too low! Attempts: {self.attempts}", fg="blue")
            elif guess > self.secret_number:
                self.feedback_label.config(text=f"Too high! Attempts: {self.attempts}", fg="red")
            else:
                self.feedback_label.config(text=f"Congratulations! You guessed it in {self.attempts} attempts!", fg="green")
                self.guess_button.config(state="disabled")
        except ValueError:
            self.feedback_label.config(text="Please enter a valid number!", fg="orange")

    def reset_game(self):
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.guess_entry.delete(0, tk.END)
        self.feedback_label.config(text="")
        self.guess_button.config(state="normal")

if __name__ == "__main__":
    root = tk.Tk()
    game = NumberGuessingGame(root)
    root.mainloop()