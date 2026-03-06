import tkinter as tk
from tkinter import messagebox
import random
import time

game_start_timestamp = 0
total_chars_typed = 0

WORD_BANK = {
    "NORMAL": [
        "apple",
        "banana",
        "cherry",
        "keyboard",
        "window",
        "python",
        "tkinter",
        "challenge",
        "speed",
        "coding",
    ],
    "HARD": ["cryptography", "synchronize", "metamorphosis", "procrastination"],
    "NIHGTMARE": ["Practice makes perfect.", "Accuacy is more important than speed."],
}
TIME_LIMIT = 10

current_difficulty = "NORMAL"
current_time_left = TIME_LIMIT
current_word = ""
score = 0
round_num = 0
total_rounds = len(WORD_BANK["NORMAL"])
words_to_use = list(WORD_BANK["NORMAL"])

BACKROUND_COLOR = "#2E3440"
FACADE_COLOR = "#E5E9F0"
timer_job = None


def reset_game():
    global score, round_num, words_to_use, current_time_left, timer_job
    score = 0
    round_num = 0
    current_time_left = TIME_LIMIT

    words_to_use = list(WORD_BANK["NORMAL"])
    random.shuffle(words_to_use)

    score_label.config(text=f"分數: {score}")
    round_label.config(text=f"回合: 0 / {total_rounds}")
    timer_label.config(text=f"計時: {TIME_LIMIT} 秒")
    word_display.config(text="點擊開始按鈕", fg=FACADE_COLOR, bg=BACKROUND_COLOR)
    input_entry.delete(0, tk.END)
    input_entry.config(state=tk.DISABLED, fg="black", bg="#D8DEE9")
    start_button.config(state=tk.NORMAL, text="開始挑戰！")
    if timer_job:
        root.after_cancel(timer_job)
        timer_job = None


def set_difficulty(difficulty):
    global current_difficulty, TIME_LIMIT, words_to_use, total_rounds
    current_difficulty = difficulty
    if difficulty == "NORMAL":
        TIME_LIMIT = 7  # noqa: E701
    elif difficulty == "HARD":
        TIME_LIMIT = 10  # noqa: E701
    else:
        TIME_LIMIT = 10  # HARD 只有 7 秒  # noqa: E701

    words_to_use = list(WORD_BANK[current_difficulty])
    total_rounds = len(words_to_use)
    reset_game()
    messagebox.showinfo("難度切換", f"已切換至 {difficulty} 模式！")


def start_game():
    global score, round_num
    reset_game()
    start_button.config(state=tk.DISABLED)
    input_entry.config(state=tk.NORMAL)
    input_entry.bind("<KeyRelease>", check_input)

    next_round()


def next_round():
    global current_time_left, current_word, round_num, timer_job

    if timer_job:
        root.after_cancel(timer_job)
        timer_job = None

    if not words_to_use:
        end_game()
        return

    round_num += 1
    current_word = words_to_use.pop(0)

    current_time_left = TIME_LIMIT

    round_label.config(text=f"回合: {round_num} / {total_rounds}")
    word_display.config(text=current_word, fg=FACADE_COLOR, bg=BACKROUND_COLOR)

    input_entry.delete(0, tk.END)
    input_entry.config(state=tk.NORMAL, fg="black", bg="#D8DEE9")
    input_entry.focus()

    update_timer()


def update_timer():
    global current_time_left, timer_job

    if current_time_left > 0:
        current_time_left -= 1
        timer_label.config(text=f"計時: {current_time_left} 秒")
        timer_job = root.after(1000, update_timer)
    else:
        timeout_handler()


def timeout_handler():
    global timer_job
    if timer_job:
        root.after_cancel(timer_job)
        timer_job = None

    input_entry.config(state=tk.DISABLED)

    word_display.config(text=f"時間到! 答案是: {current_word}", fg="#BF616A")

    root.after(2000, next_round)


def check_input(event):
    global score, timer_job

    user_input = input_entry.get().strip()
    target_word = current_word

    if not target_word.startswith(user_input):
        input_entry.config(fg="#BF616A")
    else:
        input_entry.config(fg="#A3BE8C")

    if user_input == target_word:
        score += 1
        score_label.config(text=f"分數: {score}")
        if timer_job:
            root.after_cancel(timer_job)
            timer_job = None

        input_entry.config(state=tk.DISABLED)

        word_display.config(text="正確！進入下一題...", fg="#81A1C1")

        root.after(1500, next_round)


def update_timerdd():
    global current_time_left, timer_job
    if current_time_left > 0:
        current_time_left -= 1
        timer_label.config(text=f"計時: {current_time_left} 秒")

        # 動畫效果：最後 3 秒變紅色閃爍
        if current_time_left <= 3:
            current_color = timer_label.cget("fg")
            next_color = "#BF616A" if current_color == FACADE_COLOR else FACADE_COLOR
            timer_label.config(fg=next_color)
        else:
            timer_label.config(fg=FACADE_COLOR)

        timer_job = root.after(1000, update_timer)
    else:
        timeout_handler()  # [cite: 5]


def end_game():
    global timer_job

    if timer_job:
        root.after_cancel(timer_job)
        timer_job = None

    input_entry.config(state=tk.DISABLED)
    start_button.config(state=tk.NORMAL, text="再玩一次")

    final_message = f"恭喜您完成挑戰！\n您的最終分數是: {score} / {total_rounds}"
    word_display.config(text="挑戰結束！", fg="#B48EAD")
    timer_label.config(text="計時: 0 秒")
    round_label.config(text="回合: 結束")

    messagebox.showinfo("成績結算", final_message)


def start_gamewpm():
    global score, round_num, game_start_timestamp
    game_start_timestamp = time.time()  # <--- 紀錄開始時間
    reset_game()


def end_gamewpm():
    # ... 原有的結束邏輯 ...
    total_time = time.time() - game_start_timestamp  # 計算總耗時

    # 假設總正確字元數 (簡單計算：分數 * 5)
    # 標準 WPM 定義：(總字元數 / 5) / 分鐘
    minutes = total_time / 60
    wpm = round((score) / minutes) if minutes > 0 else 0

    final_message = f"最終分數: {score} / {total_rounds}\n打字速度 (WPM): {wpm}"
    messagebox.showinfo("成績結算", final_message)


root = tk.Tk()
root.title("Exercise 1 - Speed Typing Challenge (NORMAL)")
root.geometry("600x400")
root.configure(bg=BACKROUND_COLOR)
tk.Label(
    root,
    text="速度打字挑戰",
    font=("Helvetica", 24, "bold"),
    bg=BACKROUND_COLOR,
    fg=FACADE_COLOR,
).pack(pady=10)
stats_frame = tk.Frame(root, bg=BACKROUND_COLOR)
stats_frame.pack(pady=10)
round_label = tk.Label(
    stats_frame,
    text=f"回合: 0 / {total_rounds}",
    font=("Helvetica", 14),
    bg=BACKROUND_COLOR,
    fg=FACADE_COLOR,
)
round_label.pack(side=tk.LEFT, padx=20)
timer_label = tk.Label(
    stats_frame,
    text=f"計時: {TIME_LIMIT} 秒",
    font=("Helvetica", 14),
    bg=BACKROUND_COLOR,
    fg=FACADE_COLOR,
)
timer_label.pack(side=tk.LEFT, padx=20)
score_label = tk.Label(
    stats_frame,
    text="分數: 0",
    font=("Helvetica", 14),
    bg=BACKROUND_COLOR,
    fg=FACADE_COLOR,
)
score_label.pack(side=tk.LEFT, padx=20)

tk.Label(
    root,
    text="請輸入以下單字:",
    font=("Helvetica", 16),
    bg=BACKROUND_COLOR,
    fg=FACADE_COLOR,
).pack(pady=(20, 5))
word_display = tk.Label(
    root,
    text="點擊開始按鈕",
    font=("Courier", 30, "bold"),
    bg=BACKROUND_COLOR,
    fg=FACADE_COLOR,
    padx=10,
    pady=10,
)
word_display.pack(pady=10, fill=tk.X, padx=50)
input_entry = tk.Entry(
    root,
    font=("Courier", 24),
    justify="center",
    state=tk.DISABLED,
    bg="#D8DEE9",
    fg="black",
)
input_entry.pack(pady=10, padx=50, fill=tk.X)

start_button = tk.Button(
    root,
    text="開始挑戰！",
    command=start_game,
    font=("Helvetica", 18, "bold"),
    bg="#A3BE8C",
    fg="black",
)
start_button.pack(pady=20)

root.mainloop()


def main():
    print("Hello from my-first-project!")


if __name__ == "__main__":
    main()
