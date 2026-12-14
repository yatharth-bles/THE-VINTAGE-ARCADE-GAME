
import tkinter as tk
import random
import math

# ==============================
# VINTAGE ARCADE GAME CENTER
# ==============================

BG = "#17130f"
PANEL = "#292017"
CREAM = "#e8d5ad"
GOLD = "#c49a52"
BROWN = "#765638"
RED = "#a34d36"
GREEN = "#81936a"

root = tk.Tk()
root.title("The Vintage Arcade")
root.geometry("950x650")
root.minsize(800, 580)
root.configure(bg=BG)

canvas = tk.Canvas(
    root, bg=BG, highlightthickness=0
)
canvas.pack(fill="both", expand=True)

# Game data
scores = {"player": 0, "computer": 0, "draw": 0}
current_game = None
board = [""] * 9
game_over = False
particles = []

# ==============================
# ANIMATED BACKGROUND
# ==============================

for i in range(65):
    particles.append({
        "x": random.randint(0, 950),
        "y": random.randint(0, 650),
        "speed": random.uniform(0.3, 1.5),
        "size": random.choice([1, 2, 3])
    })


def animate_background():
    canvas.delete("particle")

    for p in particles:
        p["y"] += p["speed"]

        if p["y"] > root.winfo_height():
            p["y"] = 0
            p["x"] = random.randint(
                0, root.winfo_width()
            )

        canvas.create_oval(
            p["x"], p["y"],
            p["x"] + p["size"],
            p["y"] + p["size"],
            fill=GOLD,
            outline="",
            tags="particle"
        )

    root.after(35, animate_background)


# ==============================
# SCREEN MANAGEMENT
# ==============================

def clear_screen():
    for widget in root.winfo_children():
        if widget != canvas:
            widget.destroy()

    canvas.delete("all")


def make_button(parent, text, command):
    btn = tk.Button(
        parent,
        text=text,
        command=command,
        bg=BROWN,
        fg=CREAM,
        activebackground=GOLD,
        activeforeground=BG,
        font=("Courier", 12, "bold"),
        relief="flat",
        cursor="hand2",
        padx=20,
        pady=12,
        bd=0
    )

    btn.bind(
        "<Enter>",
        lambda e: btn.config(bg=GOLD, fg=BG)
    )

    btn.bind(
        "<Leave>",
        lambda e: btn.config(bg=BROWN, fg=CREAM)
    )

    return btn


def centered_label(parent, text, size=16, color=CREAM):
    return tk.Label(
        parent,
        text=text,
        bg=PANEL,
        fg=color,
        font=("Courier", size, "bold")
    )


def show_home():
    global current_game
    current_game = None

    clear_screen()

    panel = tk.Frame(root, bg=PANEL)
    panel.place(
        relx=0.5, rely=0.5,
        anchor="center",
        width=600, height=510
    )

    centered_label(
        panel, "✦ THE VINTAGE ARCADE ✦",
        27, GOLD
    ).pack(pady=(40, 8))

    centered_label(
        panel, "EST. 1985  |  CLASSIC GAME COLLECTION",
        10, CREAM
    ).pack(pady=5)

    tk.Frame(
        panel, bg=GOLD, height=2, width=400
    ).pack(pady=20)

    centered_label(
        panel, "CHOOSE YOUR GAME", 15
    ).pack(pady=10)

    make_button(
        panel, "01  TIC TAC TOE",
        start_tic_tac_toe
    ).pack(pady=10)

    make_button(
        panel, "02  ROCK PAPER SCISSORS",
        start_rps
    ).pack(pady=10)

    make_button(
        panel, "03  SCOREBOARD",
        show_scoreboard
    ).pack(pady=10)

    centered_label(
        panel, "INSERT COIN  •  START PLAYING",
        10, GOLD
    ).pack(side="bottom", pady=25)


# ==============================
# SCOREBOARD
# ==============================

def show_scoreboard():
    clear_screen()

    panel = tk.Frame(root, bg=PANEL)
    panel.place(
        relx=0.5, rely=0.5,
        anchor="center",
        width=550, height=420
    )

    centered_label(
        panel, "HIGH SCORE RECORDS", 23, GOLD
    ).pack(pady=35)

    centered_label(
        panel, f"PLAYER WINS: {scores['player']}", 16
    ).pack(pady=15)

    centered_label(
        panel, f"COMPUTER WINS: {scores['computer']}", 16
    ).pack(pady=15)


    centered_label(
        panel, f"DRAWS: {scores['draw']}", 16
    ).pack(pady=15)

    make_button(
        panel, "BACK TO MENU", show_home
    ).pack(pady=30)


# ==============================
# TIC TAC TOE
# ==============================

def start_tic_tac_toe():
    global board, game_over, current_game

    current_game = "ttt"
    board = [""] * 9
    game_over = False

    clear_screen()

    panel = tk.Frame(root, bg=PANEL)
    panel.place(
        relx=0.5, rely=0.5,
        anchor="center",
        width=570, height=570
    )

    centered_label(
        panel, "TIC TAC TOE", 24, GOLD
    ).pack(pady=15)

    centered_label(
        panel, "YOU = X       COMPUTER = O", 11
    ).pack()

    global status
    status = centered_label(
        panel, "YOUR TURN", 13, GREEN
    )
    status.pack(pady=10)

    global game_canvas
    game_canvas = tk.Canvas(
        panel,
        width=330,
        height=330,
        bg=BG,
        highlightthickness=2,
        highlightbackground=GOLD
    )
    game_canvas.pack(pady=10)

    draw_grid()

    game_canvas.bind("<Button-1>", player_move)

    make_button(
        panel, "NEW GAME", start_tic_tac_toe
    ).pack(pady=8)

    make_button(
        panel, "MAIN MENU", show_home
    ).pack()


def draw_grid():
    for i in [110, 220]:
        game_canvas.create_line(
            i, 0, i, 330,
            fill=GOLD, width=4
        )
        game_canvas.create_line(
            0, i, 330, i,
            fill=GOLD, width=4
        )


def draw_mark(index, symbol):
    row = index // 3
    col = index % 3

    x = col * 110 + 55
    y = row * 110 + 55

    color = RED if symbol == "X" else GREEN

    if symbol == "X":
        game_canvas.create_line(
            x-25, y-25, x+25, y+25,
            fill=color, width=8,
            capstyle=tk.ROUND,
            tags="mark"
        )
        game_canvas.create_line(
            x+25, y-25, x-25, y+25,
            fill=color, width=8,
            capstyle=tk.ROUND,
            tags="mark"
        )

    else:
        game_canvas.create_oval(
            x-28, y-28, x+28, y+28,
            outline=color, width=8,
            tags="mark"
        )


def check_winner():
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, b, c in wins:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]

    return None


def end_ttt(winner):
    global game_over
    game_over = True

    if winner == "X":
        scores["player"] += 1
        status.config(text="YOU WIN!", fg=GOLD)

    elif winner == "O":
        scores["computer"] += 1
        status.config(text="COMPUTER WINS!", fg=RED)

    else:
        scores["draw"] += 1
        status.config(text="IT'S A DRAW!", fg=CREAM)


def player_move(event):
    if game_over:
        return

    col = event.x // 110
    row = event.y // 110

    if col > 2 or row > 2:
        return

    index = row * 3 + col

    if board[index]:
        return

    board[index] = "X"
    draw_mark(index, "X")

    winner = check_winner()

    if winner:
        end_ttt(winner)
        return

    if "" not in board:
        end_ttt(None)
        return

    status.config(text="COMPUTER THINKING...", fg=GOLD)

    root.after(600, computer_move)


def computer_move():
    if game_over:
        return

    empty = [i for i in range(9) if board[i] == ""]

    if not empty:
        return

    # Win if possible
    for i in empty:
        board[i] = "O"
        if check_winner() == "O":
            draw_mark(i, "O")
            end_ttt("O")
            return
        board[i] = ""

    # Block player if needed
    for i in empty:
        board[i] = "X"
        if check_winner() == "X":
            board[i] = "O"
            draw_mark(i, "O")
            winner = check_winner()
            if winner:
                end_ttt(winner)
            elif "" not in board:
                end_ttt(None)
            else:
                status.config(text="YOUR TURN", fg=GREEN)
            return
        board[i] = ""

    # Random move
    i = random.choice(empty)
    board[i] = "O"
    draw_mark(i, "O")

    winner = check_winner()

    if winner:
        end_ttt(winner)
    elif "" not in board:
        end_ttt(None)
    else:
        status.config(text="YOUR TURN", fg=GREEN)


# ==============================
# ROCK PAPER SCISSORS
# ==============================

def start_rps():
    global current_game
    current_game = "rps"

    clear_screen()

    panel = tk.Frame(root, bg=PANEL)
    panel.place(
        relx=0.5, rely=0.5,
        anchor="center",
        width=650, height=550
    )

    centered_label(
        panel, "ROCK PAPER SCISSORS", 23, GOLD
    ).pack(pady=25)

    centered_label(
        panel, "CHOOSE YOUR WEAPON", 13
    ).pack(pady=10)

    global rps_result
    rps_result = centered_label(
        panel, "READY PLAYER ONE?", 17, GREEN
    )
    rps_result.pack (pady=20)

    global rps_dispaly 
    rps_display = centered_label(
        panel, "    ?         VS         ?   ", 25, GOLD
    )
    rps_display.pack(pady=30)

    choices_frame = tk.Frame(panel, bg=PANEL)
    choices_frame.pack(pady=15)

    for choice, symbol in [
        ("rock", "ROCK")
        ("paper", "PAPER")
        ("scissors", "SCISSORS")
    ]:
       make_button(
            choices_frame,
            symbol,
            lambda c=choice: play_rps (c) # type: ignore
        ).pack(side="left", padx=7)

    make_button(
        panel, "MAIN MENU", show_home
    ) .pack(pady=25)


def play_rps (plaayer):
    computer = random.choice(
        ["rock", "paper", "scissors"]
    )

    symbols= {
        "rock": "✊",
        "paper": "✋",
      + "scissors": "✌"
    }

    rps_result.config(
        text="REVEALING...",
        fg=GOLD
    )

    rps_dispaly.config(
        text="   ?          VS          ?   "
    )

    sequence = ["3", "2", "1", "GO!"]

    def reveal(step):
        if step < len(sequence):
             rps_dispaly.config(
                text=f"            {sequence[step]}       "     
            )
             root.after(
                350,
                lambda: reveal(step +1) 
            )
        else:
            show_rps_result(player, computer, symbols) # type: ignore

    reveal(0)


def show_rps_result(player, computer, symbols):
    rps_dispaly.config(
        text=f"{symbols[player]}      VS         {symbols[computer]}",
        fg=GOLD
    )

    if player == computer:
        scores["draw"] += 1
        result = "IT'S A DRAW!"

    elif (
        (player == "rock" and computer == "scissors") or
        (player == "paper" and computer == "rock") or
        (player == "scissors" and computer == "paper")
    ):
        scores["player"] += 1
        result = "YOU WIN!"

    else:
        scores["computer"] += 1
        result = "COMPUTER WINS!"

    rps_result.config(text=result, fg=GREEN)


# ==============================
# INTRO ANIMATION
# ==============================

def intro():
    clear_screen()

    panel = tk.Frame(root, bg=PANEL)
    panel.place(
        relx=0.5, rely=0.5,
        anchor="center",
        width=650, height=380
    )

    title = centered_label(
        panel, "THE VINTAGE ARCADE",
        29, GOLD
    )
    title.pack(pady=(75, 15))

    subtitle = centered_label(
        panel, "A CLASSIC COLLECTION OF MINI GAMES",
        12, CREAM
    )
    subtitle.pack(pady=10)

    progress = tk.Label(
        panel,
        text="",
        bg=PANEL,
        fg=GREEN,
        font=("Courier", 13)
    )
    progress.pack(pady=25)

    make_button(
        panel, "START GAME  ▶",
        show_home
    ).pack(pady=15)

    frames = [
        "LOADING [■□□□□]",
        "LOADING [■■□□□]",
        "LOADING [■■■□□]",
        "LOADING [■■■■□]",
        "LOADING [■■■■■]",
        "SYSTEM READY!"
    ]

    def animate_intro(i=0):
        if i < len(frames):
            progress.config(text=frames[i])
            root.after(
                450,
                lambda: animate_intro(i+1)
            )

    animate_intro()


# ==============================
# START GAME
# ==============================

animate_background()
intro()

root.mainloop()
