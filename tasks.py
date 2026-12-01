tasks = [
    {"id": 1, "description": "Süt al", "status": "todo"},
    {"id": 2, "description": "Ders çalış", "status": "done"},
    {"id": 2, "description": "Spor yap", "status": "in-progress"},
]

for task in tasks:
    if task["status"] == "done":
        print("[x]", task["description"])
    elif task["status"] == "in-progress":
        print("[~]", task["description"])
    else:
        print("[ ]", task["description"])