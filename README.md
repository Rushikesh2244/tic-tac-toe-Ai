# 🎮 Tic-Tac-Toe with AI Player
### AI Internship – Project 2

A Python GUI game where you play Tic-Tac-Toe against an **unbeatable AI** powered by the **Minimax algorithm with Alpha-Beta Pruning**.

---

## 📁 Project Structure

```
tictactoe/
├── game.py       ← Tkinter GUI (run this)
├── ai.py         ← Minimax AI engine
└── README.md
```

---

## ⚙️ Setup & Run

```bash
# No extra packages needed — uses built-in tkinter!
python game.py
```

> If tkinter is missing on Linux: `sudo apt-get install python3-tk`

---

## 🧠 How the AI Works

```
Human plays X  →  AI plays O

Every time it's AI's turn:
  For each empty cell:
    → Simulate placing O
    → Run Minimax recursively to evaluate all future states
    → Score: +10 if AI wins, -10 if Human wins, 0 if draw
    → Alpha-Beta Pruning cuts off branches that can't improve the result
  → Pick the move with the highest score
```

The AI evaluates **every possible game state** — it is mathematically unbeatable. Best result a human can achieve is a **draw**.

---

## 🎮 Features

- 🎨 Dark-themed GUI with hover effects
- 🏆 Score tracker (You vs AI vs Draw)
- 🔴 Winning line highlighted in red
- ▶ Play Again button
- 🤖 AI move delay for natural feel

---

## 🔬 Concepts Demonstrated

| Concept | Implementation |
|---|---|
| **Game Theory** | Win/loss/draw state evaluation |
| **Minimax Algorithm** | Recursive tree search over all game states |
| **Alpha-Beta Pruning** | Cuts unnecessary branches → faster AI |
| **AI Move Prediction** | Best move selection from scored positions |
| **GUI Integration** | Tkinter with event-driven programming |
