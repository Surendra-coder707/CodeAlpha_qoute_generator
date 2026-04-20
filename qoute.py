import tkinter as tk
import requests
import random
import threading

# ------------------ SOUND ------------------
def play_sound():
    try:
        import winsound
        winsound.Beep(800, 100)
    except:
        root.bell()

# ------------------ OFFLINE QUOTES ------------------
offline_quotes = [
    ("Stay hungry, stay foolish.", "Steve Jobs"),
    ("Believe in yourself.", "Unknown"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Success is not final.", "Winston Churchill")
]

# ------------------ FETCH QUOTE ------------------
def fetch_quote():
    try:
        res = requests.get("https://api.quotable.io/random", timeout=5)
        data = res.json()
        quote = data["content"]
        author = data["author"]
    except:
        try:
            res = requests.get("https://zenquotes.io/api/random", timeout=5)
            data = res.json()[0]
            quote = data["q"]
            author = data["a"]
        except:
            quote, author = random.choice(offline_quotes)

    root.after(0, fade_out_in, quote, author)

# ------------------ FADE ANIMATION ------------------
def fade_out_in(quote, author, alpha=1.0):
    if alpha > 0:
        val = int(255 * alpha)
        color = f"#{val:02x}{val:02x}{val:02x}"
        quote_label.config(fg=color)
        root.after(30, lambda: fade_out_in(quote, author, alpha - 0.1))
    else:
        quote_label.config(text=quote)
        author_label.config(text=f"- {author}")
        fade_in()

def fade_in(alpha=0):
    if alpha <= 1:
        val = int(255 * alpha)
        color = f"#{val:02x}{val:02x}{val:02x}"
        quote_label.config(fg=color)
        author_label.config(fg=color)
        root.after(30, lambda: fade_in(alpha + 0.1))
    else:
        btn_new.config(state="normal", text="New Quote")

# ------------------ GRADIENT BG (ON CLICK) ------------------
colors = ["#ff9a9e", "#fad0c4", "#a18cd1", "#84fab0", "#8fd3f4", "#fbc2eb"]
current_color_index = 0

def change_bg_smooth():
    global current_color_index

    start = root["bg"]
    end = colors[current_color_index]

    current_color_index = (current_color_index + 1) % len(colors)

    smooth_transition(start, end)

def smooth_transition(start, end, step=0):
    if step > 20:
        return

    r1, g1, b1 = root.winfo_rgb(start)
    r2, g2, b2 = root.winfo_rgb(end)

    r = int(r1 + (r2 - r1) * step / 20) // 256
    g = int(g1 + (g2 - g1) * step / 20) // 256
    b = int(b1 + (b2 - b1) * step / 20) // 256

    color = f"#{r:02x}{g:02x}{b:02x}"

    root.config(bg=color)
    frame.config(bg=color)
    canvas.config(bg=color)
    quote_label.config(bg=color)
    author_label.config(bg=color)

    root.after(20, lambda: smooth_transition(start, end, step + 1))

# ------------------ BUTTON CLICK ------------------
def get_quote():
    play_sound()
    change_bg_smooth()

    quote_label.config(text="Loading...")
    author_label.config(text="")
    btn_new.config(state="disabled", text="Loading...")

    threading.Thread(target=fetch_quote).start()

# ------------------ FLOWER ANIMATION ------------------
def create_flower():
    x = random.randint(0, 500)
    flower = canvas.create_text(x, 0, text="🌸💕", font=("Arial", 14))
    fall(flower)

def fall(flower):
    canvas.move(flower, 0, 5)
    pos = canvas.coords(flower)
    if pos[1] < 350:
        root.after(30, lambda: fall(flower))
    else:
        canvas.delete(flower)

def flower_animation():
    for _ in range(15):
        create_flower()

# ------------------ SAVE FAVORITE ------------------
def save_favorite():
    play_sound()
    with open("favorites.txt", "a", encoding="utf-8") as f:
        f.write(quote_label.cget("text") + "\n")
        f.write(author_label.cget("text") + "\n\n")

    flower_animation()

# ------------------ VIEW FAVORITES ------------------
def view_favorites():
    win = tk.Toplevel(root)
    win.title("Favorites ❤️")
    win.geometry("400x300")

    text = tk.Text(win, wrap="word")
    text.pack(expand=True, fill="both")

    try:
        with open("favorites.txt", "r", encoding="utf-8") as f:
            text.insert("1.0", f.read())
    except:
        text.insert("1.0", "No favorites yet.")

# ------------------ WINDOW ------------------
root = tk.Tk()
root.title("Quote Generator 🔥")
root.geometry("520x350")

canvas = tk.Canvas(root, width=520, height=350, highlightthickness=0)
canvas.place(x=0, y=0)

quote_label = tk.Label(root, text="", wraplength=450, font=("Helvetica", 14, "bold"))
quote_label.pack(pady=30)

author_label = tk.Label(root, text="", font=("Helvetica", 11, "italic"))
author_label.pack()

frame = tk.Frame(root)
frame.pack(pady=20)

# Buttons
btn_new = tk.Button(frame, text="New Quote", command=get_quote, bg="#F11C1C", fg="black", width=12)
btn_new.grid(row=0, column=0, padx=5)

btn_save = tk.Button(frame, text="❤️ Save", command=save_favorite, bg="#F13434", fg="black", width=10)
btn_save.grid(row=0, column=1, padx=5)

btn_view = tk.Button(frame, text="📁 View", command=view_favorites, bg="#F22828", fg="black", width=10)
btn_view.grid(row=0, column=2, padx=5)

# Default UI
root.config(bg="#1a1a1c")
frame.config(bg="#1a1a1c")
canvas.config(bg="#1a1a1c")
quote_label.config(bg="#1a1a1c", fg="white")
author_label.config(bg="#1a1a1c", fg="#000000")

# Start
get_quote()

root.mainloop()