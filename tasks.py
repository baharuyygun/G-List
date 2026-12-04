import json
import os

from datetime import datetime

TASKS_FILE = "tasks.json"

TODO = "todo"
IN_PROGRESS = "in-progress"
DONE = "done"

VALID_STATUSES = [TODO, IN_PROGRESS, DONE]
EMPTY_MESSAGES =   {
    TODO: "Yapılacak görev yok.",
    IN_PROGRESS: "Devam eden görev yok.",
    DONE: "Bitirilmiş görev yok."
}

def backup_corrupt_file():
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup_name = f"tasks.corrupt-{stamp}.json"
    os.replace(TASKS_FILE, backup_name)
    print(f"Uyarı: {TASKS_FILE} okunamadı. Bozuk dosya {backup_name} olarak kaydedildi.")

def is_valid_task(task):
    if not isinstance(task, dict):
        return False
    if not isinstance(task.get("id"), int):
        return False
    if not isinstance(task.get("description"), str):
        return False
    if task.get("status") not in VALID_STATUSES:
        return False
    return True

def load_tasks():
    if not os.path.isfile(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        backup_corrupt_file()
        return []
    if not isinstance(data, list):
        backup_corrupt_file()
        return []
    for task in data:
        if not is_valid_task(task):
            backup_corrupt_file()
            return[]
    return data

def save_tasks():
    temp_file = TASKS_FILE + ".temp"
    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False)
    os.replace(temp_file, TASKS_FILE)

tasks = load_tasks()

def print_tasks(task_list):
    for task in task_list:
        print(task["id"], task["description"], task["status"])


def list_tasks(status=None):
    if status is None:
        return tasks, None
    if status not in VALID_STATUSES:
        return None, f"Geçersiz Durum: {status}"
    result = []
    for task in tasks:
        if task["status"] == status:
            result.append(task)
    return result, None

def show_tasks(status=None):
    items, error = list_tasks(status)
    if error:
        print("Hata:", error)
    elif not items:
        if status is None:
            print("Henüz görev yok.")
        else:
            print(EMPTY_MESSAGES[status])
    else:
        print_tasks(items)

def next_id():
    if not tasks:
        return 1
    highest = 0
    for task in tasks:
        if task["id"] > highest:
            highest = task["id"]
    return highest + 1

def add_task(description):
    if not description or not description.strip():
        return None, "Açıklama boş olamaz."
    task ={
        "id":next_id(),
        "description": description.strip(),
        "status": TODO,
    }
    tasks.append(task)
    save_tasks()
    return task, None

def find_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None

def update_task(task_id, new_description):
    if not new_description or not new_description.strip():
        return None, "Yeni açıklama boş olamaz."
    task = find_task(task_id)
    if task is None:
        return None, f"ID {task_id} bulunamadı."
    task["description"] = new_description.strip()
    save_tasks()
    return task, None

def delete_task(task_id):
    task = find_task(task_id)
    if task is None:
        return None, f"ID {task_id} bulunamadı."
    tasks.remove(task)
    save_tasks()
    return task, None

def set_status(task_id, status):
    if status not in VALID_STATUSES:
        return None, f"Geçersiz: {status}."
    task = find_task(task_id)
    if task is None:
        return None, f"ID {task_id} bulunamadı."
    task["status"] = status
    save_tasks()
    return task, None

def find_duplicate(description):
    wanted = description.strip().lower()
    for task in tasks:
        if task["description"].strip().lower() == wanted:
            return task
    return None











