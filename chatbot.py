import tkinter as tk
from tkinter import scrolledtext
import random
from responses import questions, answers
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

vectorizer = TfidfVectorizer()

def get_response(user_input):
    user_input = user_input.lower()

    all_text = questions + [user_input]
    vectors = vectorizer.fit_transform(all_text)

    similarity = cosine_similarity(vectors[-1], vectors[:-1])
    index = similarity.argmax()
    score = similarity[0][index]

    if score > 0.5:
        return answers[index]
    else:
        return random.choice([
            "The Upside Down is unclear… ask again.",
            "Hmm… even Dustin couldn't figure that out.",
            "Try asking something about Hawkins or Eleven."
        ])

def send_message(event=None):
    user_input = entry.get()

    if user_input.strip() == "":
        return

    chat_area.config(state=tk.NORMAL)

    chat_area.insert(tk.END, "You: " + user_input + "\n", "user")

    response = get_response(user_input)
    chat_area.insert(tk.END, "Bot: " + response + "\n\n", "bot")

    chat_area.config(state=tk.DISABLED)
    chat_area.yview(tk.END)

    entry.delete(0, tk.END)

# Window setup
window = tk.Tk()
window.title("Stranger Things AI Chatbot")
window.geometry("520x620")
window.config(bg="#0b0b0b")

# Chat area
chat_area = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    font=("Consolas", 12),
    bg="#0b0b0b",
    fg="#ff2e2e",
    insertbackground="white"
)
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_area.config(state=tk.DISABLED)

# Styling
chat_area.tag_config("user", foreground="#00ff9f")
chat_area.tag_config("bot", foreground="#ff2e2e")

# Entry
entry = tk.Entry(
    window,
    font=("Consolas", 12),
    bg="#1a1a1a",
    fg="white",
    insertbackground="white",
    relief=tk.FLAT
)
entry.pack(padx=10, pady=10, fill=tk.X, ipady=8)

entry.bind("<Return>", send_message)

# Button
send_button = tk.Button(
    window,
    text="Send",
    command=send_message,
    bg="#ff2e2e",
    fg="black",
    font=("Arial", 10, "bold"),
    relief=tk.FLAT
)
send_button.pack(pady=5)

# 🔥 AUTO WELCOME MESSAGE
chat_area.config(state=tk.NORMAL)
chat_area.insert(tk.END, "Bot: Welcome to Hawkins... 🌫️\n\n", "bot")
chat_area.config(state=tk.DISABLED)

window.mainloop()