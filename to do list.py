import os

FILE = "tasks.txt"

def load():
    return [line.strip().split('|') for line in open(FILE)] if os.path.exists(FILE) else []

def save(tasks):
    with open(FILE, "w") as f:
        [f.write(f"{t}|{s}\n") for t, s in tasks]

tasks = load()
while True:
    print("\n" + "\n".join(f"{i}. [{'x' if s=='1' else ' '}] {t}" for i, (t, s) in enumerate(tasks, 1)))
    cmd = input("\n[a]dd, [d]el, [c]omplete, [q]uit: ").lower()
    
    if cmd == 'a':
        tasks.append([input("Task: "), "0"])
    elif cmd == 'c' and tasks:
        tasks[int(input("Number: "))-1][1] = "1"
    elif cmd == 'd' and tasks:
        tasks.pop(int(input("Number: "))-1)
    elif cmd == 'q':
        break
    save(tasks)