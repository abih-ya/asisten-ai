import customtkinter as ctk
import threading
import time
from assistant_ai import handle_input

ctk.set_appearance_mode("dark")   # dark / light
ctk.set_default_color_theme("blue")


def process_ai_response(user_text):
    time.sleep(1.5)  # Simulasi delay pemrosesan
    response = handle_input(user_text)

    chat_box.configure(state="normal")
    chat_box.delete("end-2l", "end-1l")  # Hapus "Mikel sedang mengetik..."
    chat_box.insert("end", f"Mikel: {response}\n")
    chat_box.configure(state="disabled")
    chat_box.see("end")

def send_message():
    user_text = entry.get()

    if not user_text.strip():
        return

    chat_box.configure(state="normal")
    chat_box.insert("end", f"Kamu: {user_text}\n")
    chat_box.insert("end", "Mikel sedang mengetik...\n")
    chat_box.configure(state="disabled")
    chat_box.see("end")
    
    entry.delete(0, "end")
    threading.Thread(
    target=process_ai_response,
    args=(user_text,),
    daemon=True
).start()

# Window
app = ctk.CTk()
app.title("Mikel AI Assistant")
app.geometry("520x600")

# Chat box
chat_box = ctk.CTkTextbox(app, width=480, height=450)
chat_box.pack(padx=20, pady=20)
chat_box.configure(state="disabled")

# Input frame
input_frame = ctk.CTkFrame(app)
input_frame.pack(padx=20, pady=10, fill="x")

entry = ctk.CTkEntry(input_frame, placeholder_text="Ketik perintah...")
entry.pack(side="left", padx=(10, 5), pady=10, fill="x", expand=True)

send_btn = ctk.CTkButton(input_frame, text="Kirim", command=send_message)
send_btn.pack(side="right", padx=(5, 10), pady=10)

entry.bind("<Return>", lambda event: send_message())

app.mainloop()
