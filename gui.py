import tkinter as tk
from tkinter.scrolledtext import ScrolledText
import threading
from assistant import listen_and_respond

root = tk.Tk()
root.title("Local AI Voice Assistant")
root.geometry("500x600")
root.configure(bg="#1e1e1e")

chat_box = ScrolledText(root, wrap=tk.WORD, font=("Arial", 12), bg="#2b2b2b", fg="white")
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_box.insert(tk.END, "Assistant ready...\n\n")
chat_box.config(state=tk.DISABLED)

status_label = tk.Label(root, text="Idle", bg="#1e1e1e", fg="lightgreen")
status_label.pack()

def update_chat(user_text, ai_text):
    chat_box.config(state=tk.NORMAL)
    chat_box.insert(tk.END, f"You: {user_text}\nAssistant: {ai_text}\n\n")
    chat_box.config(state=tk.DISABLED)
    chat_box.yview(tk.END)

def run_assistant():
    status_label.config(text="Listening...", fg="orange")
    user_text, ai_text = listen_and_respond()
    update_chat(user_text, ai_text)
    status_label.config(text="Idle", fg="lightgreen")

def start_listening():
    threading.Thread(target=run_assistant).start()

tk.Button(root, text="🎤 Start Listening", command=start_listening, bg="#4CAF50", fg="white").pack(pady=10)
tk.Button(root, text="Exit", command=root.destroy, bg="#f44336", fg="white").pack()

root.mainloop()
