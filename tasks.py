tasks = [
    {"id": 1, "description": "Süt al", "status": "done"},
    {"id": 2, "description": "Ders çalış", "status": "todo"},
]

print (tasks)
#print (tasks[10])
print (tasks[0]["description"])
print (len(tasks))

new_task = {"id": 3, "description": "Sor yap", "status": "todo"}
tasks.append(new_task)

print(len(tasks))
print(tasks[2]["description"])