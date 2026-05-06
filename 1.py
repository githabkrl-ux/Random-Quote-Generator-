import tkinter as tk
from tkinter import messagebox
import random
import json
import os

# ---------- Данные ----------
quotes = [
    {"text": "Стремитесь не к успеху, а к ценностям, которые он даёт", "author": "Альберт Эйнштейн", "topic": "Саморазвитие"},
    {"text": "Сложнее всего начать действовать, всё остальное зависит только от упорства", "author": "Амелия Эрхарт", "topic": "Мотивация"},
    {"text": "Надо любить жизнь больше, чем смысл жизни", "author": "Фёдор Достоевский", "topic": "Философия"},
    {"text": "Неосмысленная жизнь не стоит того, чтобы жить", "author": "Сократ", "topic": "Философия"},
    {"text": "Научитесь говорить ""я не знаю"", и это уже будет прогресс", "author": "Моисей Маймонид", "topic": "Познание"},
    {"text": "У всего есть своя красота, но не каждый может её увидеть", "author": "Конфуций", "topic": "Восприятие"},
    {"text": "Если нет ветра, беритесь за вёсла", "author": "Латины", "topic": "Действие"},
    {"text": "Мы становимся тем, о чём мы думаем", "author": "Эрл Найтингейл", "topic": "Психология"},
    {"text": "Я не жертва обстоятельств, я - результат моих решений", "author": "Стивен Кови", "topic": "Ответственность"},
    {"text": "Я не провалил тест. Я просто нашёл сто способов написать его неправильно", "author": "Бенджамин Франклин", "topic": "Оптимизм"},
    {"text": "Беда не приходит одна, но и удача тоже", "author": "Ромен Роллан", "topic": "Жизнь"},
    {"text": "Велики те, кто видит, что миром правят мысли", "author": "Ральф Эмерсон", "topic": "Мудрость"}
]

history = []

FILE_NAME = "history.json"

# ---------- Функции ----------
def generate_quote():
    filtered = filter_quotes()
    if not filtered:
        messagebox.showwarning( "Предупреждение", "Ни одна цитата не соответствует фильтру!")
        return

    quote = random.choice(filtered)
    display_quote(quote)
    history.append(quote)
    update_history_list()

def display_quote(quote):
    quote_text.set(f'"{quote["text"]}"')
    quote_author.set(f'- {quote["author"]} ({quote["topic"]})')

def update_history_list():
    history_listbox.delete(0, tk.END)
    for q in history:
        history_listbox.insert(tk.END, f'{q["author"]}: {q["text"]}')

def filter_quotes():
    author = author_filter.get().strip().lower()
    topic = topic_filter.get().strip().lower()

    filtered = quotes
    if author:
        filtered = [q for q in filtered if author in q["author"].lower()]
    if topic:
        filtered = [q for q in filtered if topic in q["topic"].lower()]

    return filtered

def add_quote():
    text = new_text.get().strip()
    author = new_author.get().strip()
    topic = new_topic.get().strip()

    if not text or not author or not topic:
        messagebox.showerror("Error", "All fields must be filled!")
        return

    new_q = {"text": text, "author": author, "topic": topic}
    quotes.append(new_q)

    new_text.set("")
    new_author.set("")
    new_topic.set("")

    messagebox.showinfo("Success", "Quote added!")

def save_history():
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=4)
    messagebox.showinfo("Saved", "History saved!")

def load_history():
    global history
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            history = json.load(f)
        update_history_list()
        messagebox.showinfo("Loaded", "History loaded!")
    else:
        messagebox.showwarning("Warning", "No saved file found!")

# ---------- GUI ----------
root = tk.Tk()
root.title("Random Quote Generator")

quote_text = tk.StringVar()
quote_author = tk.StringVar()

author_filter = tk.StringVar()
topic_filter = tk.StringVar()

new_text = tk.StringVar()
new_author = tk.StringVar()
new_topic = tk.StringVar()

# Отображение цитаты
tk.Label(root, textvariable=quote_text, wraplength=400, font=("Arial", 12)).pack(pady=10)
tk.Label(root, textvariable=quote_author, font=("Arial", 10, "italic")).pack()

# Кнопка генерации
tk.Button(root, text="Generate Quote", command=generate_quote).pack(pady=10)

# Фильтры
tk.Label(root, text="Filter by Author").pack()
tk.Entry(root, textvariable=author_filter).pack()

tk.Label(root, text="Filter by Topic").pack()
tk.Entry(root, textvariable=topic_filter).pack()

# История
tk.Label(root, text="History").pack()
history_listbox = tk.Listbox(root, width=60, height=10)
history_listbox.pack()

# Добавление новой цитаты
tk.Label(root, text="Add New Quote").pack(pady=5)

tk.Entry(root, textvariable=new_text, width=50).pack()
tk.Entry(root, textvariable=new_author, width=50).pack()
tk.Entry(root, textvariable=new_topic, width=50).pack()

tk.Button(root, text="Add Quote", command=add_quote).pack(pady=5)

# Сохранение / загрузка
tk.Button(root, text="Save History", command=save_history).pack(side="left", padx=10, pady=10)
tk.Button(root, text="Load History", command=load_history).pack(side="right", padx=10, pady=10)

root.mainloop()

