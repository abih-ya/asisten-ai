import json
import os
import subprocess
from urllib import response
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MEMORY_FILE = "memory/todo.json"

def handle_input(user_input):
    return response

def load_todos():
    if not os.path.exists(MEMORY_FILE):
        return []
    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get("todos", [])

def save_todos(todos):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump({"todos": todos}, f, ensure_ascii=False, indent=2)

def add_todo(task):
    todos = load_todos()
    todos.append(task)
    save_todos(todos)
    return f"✅ Tugas ditambahkan: {task}"

def show_todos():
    todos = load_todos()
    if not todos:
        return "📭 Belum ada tugas"
    result = "📋 Daftar Tugas:\n"
    for i, task in enumerate(todos, 1):
        result += f"{i}. {task}\n"
    return result

def get_mode():
    try:
        with open("mode.txt", "r") as f:
            return f.read().strip()
    except:
        return "santai"

def set_mode(mode):
    with open("mode.txt", "w") as f:
        f.write(mode)

def open_app(app_name):
    if not isinstance(app_name, str) or not app_name.strip():
        return "❌ Nama aplikasi tidak valid"
    
    apps = {
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "notepad": "notepad",
        "calculator": "calc",
        "vscode": "code",
        "cmd": "cmd",
        "edge": r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    }

    app_name = app_name.lower().strip()

    if app_name not in apps:
        return f"❌ Aplikasi: '{app_name}' tidak dikenali"
    subprocess.Popen(apps[app_name], shell=True)
    return f"🚀 Membuka: {app_name}"

def handle_input(user_input):
    user_input = user_input.strip()

    if user_input.lower().startswith("tambah tugas"):
        task = user_input.replace("tambah tugas", "").strip()
        return add_todo(task)

    if user_input.lower() in ["tampilkan tugas", "lihat tugas"]:
        return show_todos()
    
    if user_input.lower().startswith("buka"):
        app = user_input.lower().replace("buka", "").strip()
        return open_app(app)

    if user_input.lower() == "exit":
        return "Mikel pamit."
    
    if user_input.lower() == "mode kerja":
        set_mode("kerja")
        return "IQ 999 Active"

    if user_input.lower() == "mode santai":
        set_mode("santai")
        return "Sini duduk sambil ngopi"

    mode = get_mode()

    base_prompt = """
Kamu adalah asisten pribadi di laptop dan nama kamu Mikel.

ATURAN ACTION:
- Jika user berniat membuka aplikasi, balas dengan format:
  ACTION: buka_namaaplikasi

Contoh:
User: aku mau browsing
Jawaban: ACTION: buka_chrome

User: aku mau ngoding
Jawaban: ACTION: buka_vscode

Jika tidak perlu aksi, jawab normal.

jika butuh beberapa langkah untuk menyelesaikan tugas, buat rencana dengan format:
   PLAN:
    - buka_vscode
    - buka_folder_project

jika hanya satu langkah, gunakan ACTION saja.
"""

    if mode == "kerja":
        system_prompt = base_prompt + "\nKamu asisten kerja, jawab singkat, pintar dan fokus."
    else:
        system_prompt = base_prompt + "\nKamu asisten santai dan ramah."

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]
    )

    ai_reply = response.choices[0].message.content.strip()
    
    if ai_reply.startswith("ACTION:"):
        action = ai_reply.replace("ACTION:", "").strip()

        if not action:
            return "❌ Aksi tidak valid"
        
        if action.startswith("buka_"):
            app = action.replace("buka_", "").strip()
            if not app:
                return "❌ Nama aplikasi tidak valid"
            return open_app(app)
        
    if ai_reply.startswith("PLAN:"):
        steps = ai_reply.replace("PLAN:", "").strip().split("-")
        
        for step in steps:
            step = step.strip()
            if step.startswith("buka_"):
                app = step.replace("buka_", "")
                return open_app(app)
            return "\n".join(open_app(step.replace("buka_", "")) for step in steps if step.startswith("buka_"))
    return ai_reply

