"""
game.py — Tic-Tac-Toe GUI with Tkinter
AI Internship Project 2

Features:
  • Beautiful dark-themed GUI
  • Unbeatable AI using Minimax + Alpha-Beta Pruning
  • Animated winning line highlight
  • Score tracker (Human vs AI)
  • Play Again button
  • Human always plays X, AI always plays O
"""

import tkinter as tk
from tkinter import font as tkfont
import threading
import time

from ai import best_move, check_winner, HUMAN, AI, EMPTY


# ── Theme ─────────────────────────────────────────────────────────────────────
BG          = "#1a1a2e"
CELL_BG     = "#16213e"
CELL_HOVER  = "#0f3460"
CELL_WIN    = "#e94560"
X_COLOR     = "#00d4ff"
O_COLOR     = "#ff6b6b"
TEXT_COLOR  = "#eaeaea"
ACCENT      = "#e94560"
DRAW_COLOR  = "#f5a623"


class TicTacToeApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tic-Tac-Toe  |  AI vs Human")
        self.resizable(False, False)
        self.configure(bg=BG)

        # State
        self.board       = [[EMPTY]*3 for _ in range(3)]
        self.buttons     = [[None]*3 for _ in range(3)]
        self.human_score = 0
        self.ai_score    = 0
        self.draw_score  = 0
        self.game_over   = False

        self._build_ui()
        self._center_window()

    # ── UI Construction ───────────────────────────────────────────────────────

    def _build_ui(self):
        # Fonts
        self.title_font  = tkfont.Font(family="Segoe UI", size=18, weight="bold")
        self.cell_font   = tkfont.Font(family="Segoe UI", size=42, weight="bold")
        self.score_font  = tkfont.Font(family="Segoe UI", size=13, weight="bold")
        self.status_font = tkfont.Font(family="Segoe UI", size=13)
        self.btn_font    = tkfont.Font(family="Segoe UI", size=11, weight="bold")

        # Title
        tk.Label(self, text="TIC-TAC-TOE", font=self.title_font,
                 bg=BG, fg=ACCENT).pack(pady=(20, 4))
        tk.Label(self, text="You are X  •  AI is O", font=self.status_font,
                 bg=BG, fg="#888888").pack(pady=(0, 10))

        # Score bar
        score_frame = tk.Frame(self, bg=BG)
        score_frame.pack(pady=(0, 14))

        self._score_label(score_frame, "YOU", X_COLOR, 0)
        tk.Label(score_frame, text=" — ", font=self.score_font,
                 bg=BG, fg="#555555").grid(row=0, column=1)
        self._score_label(score_frame, "AI", O_COLOR, 2)
        tk.Label(score_frame, text="  DRAW  ", font=self.score_font,
                 bg=BG, fg="#555555").grid(row=0, column=3)
        self.draw_var = tk.StringVar(value="0")
        tk.Label(score_frame, textvariable=self.draw_var,
                 font=self.score_font, bg=BG, fg=DRAW_COLOR).grid(row=0, column=4)

        # Board
        board_frame = tk.Frame(self, bg=ACCENT, padx=3, pady=3)
        board_frame.pack(padx=30)

        for r in range(3):
            for c in range(3):
                btn = tk.Button(
                    board_frame,
                    text="", font=self.cell_font,
                    width=3, height=1,
                    bg=CELL_BG, fg=TEXT_COLOR,
                    relief="flat", bd=0,
                    activebackground=CELL_HOVER,
                    cursor="hand2",
                    command=lambda row=r, col=c: self._human_move(row, col),
                )
                btn.grid(row=r, column=c, padx=2, pady=2, ipadx=10, ipady=10)
                btn.bind("<Enter>", lambda e, b=btn: self._on_hover(b, True))
                btn.bind("<Leave>", lambda e, b=btn: self._on_hover(b, False))
                self.buttons[r][c] = btn

        # Status label
        self.status_var = tk.StringVar(value="Your turn!  Click a cell to play.")
        tk.Label(self, textvariable=self.status_var,
                 font=self.status_font, bg=BG, fg=TEXT_COLOR,
                 wraplength=320).pack(pady=14)

        # Play Again button
        self.play_again_btn = tk.Button(
            self, text="▶  Play Again", font=self.btn_font,
            bg=ACCENT, fg="white", relief="flat", bd=0,
            padx=20, pady=8, cursor="hand2",
            activebackground="#c73652",
            command=self._reset_game,
        )
        self.play_again_btn.pack(pady=(0, 20))
        self.play_again_btn.config(state="disabled")

    def _score_label(self, parent, title, color, col):
        tk.Label(parent, text=f"{title}: ", font=self.score_font,
                 bg=BG, fg="#aaaaaa").grid(row=0, column=col)
        var = tk.StringVar(value="0")
        tk.Label(parent, textvariable=var,
                 font=self.score_font, bg=BG, fg=color).grid(row=0, column=col)
        if title == "YOU":
            self.human_var = var
        else:
            self.ai_var = var

    def _center_window(self):
        self.update_idletasks()
        w, h = self.winfo_width(), self.winfo_height()
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f"+{(sw-w)//2}+{(sh-h)//2}")

    # ── Hover Effect ──────────────────────────────────────────────────────────

    def _on_hover(self, btn, entering):
        if btn["text"] == "" and not self.game_over:
            btn.config(bg=CELL_HOVER if entering else CELL_BG)

    # ── Game Logic ────────────────────────────────────────────────────────────

    def _human_move(self, r, c):
        if self.game_over or self.board[r][c] != EMPTY:
            return
        self._place(r, c, HUMAN)
        if self._check_end():
            return
        self.status_var.set("🤖  AI is thinking...")
        self._disable_board()
        # AI move in thread so UI doesn't freeze
        threading.Thread(target=self._ai_move_delayed, daemon=True).start()

    def _ai_move_delayed(self):
        time.sleep(0.4)   # small delay feels more natural
        move = best_move(self.board)
        if move:
            self.after(0, lambda: self._do_ai_move(*move))

    def _do_ai_move(self, r, c):
        self._place(r, c, AI)
        if not self._check_end():
            self._enable_board()
            self.status_var.set("Your turn!  Click a cell to play.")

    def _place(self, r, c, player):
        self.board[r][c] = player
        color = X_COLOR if player == HUMAN else O_COLOR
        self.buttons[r][c].config(
            text=player, fg=color,
            bg=CELL_BG, state="disabled",
            disabledforeground=color,
        )

    def _check_end(self):
        winner, winning_line = check_winner(self.board)
        if winner == HUMAN:
            self._end_game(winning_line, win_color=X_COLOR,
                           msg="🎉  You win! Congratulations!")
            self.human_score += 1
            self.human_var.set(str(self.human_score))
            return True
        if winner == AI:
            self._end_game(winning_line, win_color=O_COLOR,
                           msg="🤖  AI wins! Better luck next time.")
            self.ai_score += 1
            self.ai_var.set(str(self.ai_score))
            return True
        if winner == "draw":
            self._end_game([], win_color=DRAW_COLOR,
                           msg="🤝  It's a draw!")
            self.draw_score += 1
            self.draw_var.set(str(self.draw_score))
            return True
        return False

    def _end_game(self, winning_line, win_color, msg):
        self.game_over = True
        self._disable_board()
        # Highlight winning cells
        for (r, c) in winning_line:
            self.buttons[r][c].config(bg=CELL_WIN, disabledforeground="white")
        self.status_var.set(msg)
        self.play_again_btn.config(state="normal")

    def _reset_game(self):
        self.board = [[EMPTY]*3 for _ in range(3)]
        self.game_over = False
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(
                    text="", bg=CELL_BG,
                    state="normal",
                    disabledforeground=TEXT_COLOR,
                )
        self.status_var.set("Your turn!  Click a cell to play.")
        self.play_again_btn.config(state="disabled")

    def _disable_board(self):
        for r in range(3):
            for c in range(3):
                if self.board[r][c] == EMPTY:
                    self.buttons[r][c].config(state="disabled")

    def _enable_board(self):
        for r in range(3):
            for c in range(3):
                if self.board[r][c] == EMPTY:
                    self.buttons[r][c].config(state="normal")


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app = TicTacToeApp()
    app.mainloop()
