import sys
import tasks

def print_help():
    print("Kullanım:")
    print('     python cli.py add "açıklama')
    print("     python cli.py list  [todo|in-progress|done")


if len (sys.argv) < 2:
    print_help()
    sys.exit()

command = sys.argv[1]

if command == "add":
    if len (sys.argv) < 3:
        print("Hata: add komutu için açıklama yaz.")
    else:
        description = sys.argv[2]
        task, error = tasks.add_task(description)
        if error:
            print("Hata: ", error)
        else:
            print(f"Görev Eklendi. (ID:{task['id']})")

elif command =="list":
    if len (sys.argv) < 3:
        tasks.show_tasks()
    else:
        status = sys.argv[2]
        tasks.show_tasks(status)

elif command == "delete":
    if len (sys.argv) < 3:
        print("Hata: delete komutu için ID yaz.")
    else:
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Hata: ID bir sayı olmalı.")
        task, error = tasks.delete_task(task_id)
        if error:
            print("Hata: ", error)
        else:
            print(f"Görev silindi: {task['description']}")

else:
    print(f"Bilinmeyen komut: {command}")
    print_help()


