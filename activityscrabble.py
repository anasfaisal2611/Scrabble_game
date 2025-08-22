import tkinter as tk
from tkinter import messagebox
# Scrabble points
points = {
    'A': 1, 'B': 3, 'C': 3, 'D': 2, 'E': 1, 'F': 4,
    'G': 2, 'H': 4, 'I': 1, 'J': 8, 'K': 5, 'L': 1,
    'M': 3, 'N': 1, 'O': 1, 'P': 3, 'Q': 10, 'R': 1,
    'S': 1, 'T': 1, 'U': 1, 'V': 4, 'W': 4, 'X': 8,
    'Y': 4, 'Z': 10
}
# Score calculation function
def compute_score(word):
    return sum(points.get(char.upper(), 0) for char in word)
# Event function for the button
def check_winner():
    word1 = entry1.get()
    word2 = entry2.get()
    score1 = compute_score(word1)
    score2 = compute_score(word2)
    if score1 > score2:
        result = "🏆 Player 1 jeet gaya :)"
    elif score2 > score1:
        result = "🏆 Player 2 jeet gaya :)"
    else:
        result = "🤝 Koi nhi jeeta :("
    result_label.config(
        text=f"Player 1: {score1} points\nPlayer 2: {score2} points\n\n{result}"
    )
# GUI Setup
root = tk.Tk()
root.title("💥 Scrabble Showdown 💥")
root.geometry("420x360")
root.config(bg="#1e1e1e")
font_title = ("Segoe UI", 16, "bold")
font_label = ("Segoe UI", 12)
font_button = ("Segoe UI", 11, "bold")
font_result = ("Segoe UI", 12, "bold")
# Title
tk.Label(root, text="Scrabble Word Battle 🆚", font=font_title, bg="#1e1e1e", fg="#00ffff").pack(pady=10)
# Player 1 input
tk.Label(root, text="Player 1 Word:", font=font_label, bg="#1e1e1e", fg="white").pack()
entry1 = tk.Entry(root, font=font_label, bg="#333", fg="white", insertbackground='white')
entry1.pack(pady=5)
# Player 2 input
tk.Label(root, text="Player 2 Word:", font=font_label, bg="#1e1e1e", fg="white").pack()
entry2 = tk.Entry(root, font=font_label, bg="#333", fg="white", insertbackground='white')
entry2.pack(pady=5)
# Submit button
tk.Button(root, text="⚔️  Check Winner", font=font_button, bg="#00b894", fg="white", command=check_winner).pack(pady=15)
# Result label
result_label = tk.Label(root, text="", font=font_result, bg="#1e1e1e", fg="#fdcb6e", justify="center")
result_label.pack(pady=10)
root.mainloop()

