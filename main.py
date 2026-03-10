# taskmanager.py
import json
import os
import argparse
from datetime import datetime

DATA_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def add_task(description, priority="medium"):
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "description": description,
        "done": False,
        "priority": priority.lower(),
        "created": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"✓ Aggiunto: {description} (priorità: {priority})")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("Nessun task. Inizia con 'add'!")
        return
    for t in tasks:
        status = "✓" if t["done"] else " "
        prio = t["priority"].upper()
        print(f"[{status}] #{t['id']:2} | {prio:6} | {t['description']}")

def complete_task(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f"✓ Completato: {t['description']}")
            return
    print(f"Task #{task_id} non trovato.")

def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers(dest="command")

    add_p = subparsers.add_parser("add", help="Aggiungi task")
    add_p.add_argument("description", nargs="+")
    add_p.add_argument("-p", "--priority", default="medium", choices=["low", "medium", "high"])

    subparsers.add_parser("list", help="Mostra tutti i task")
    complete_p = subparsers.add_parser("done", help="Segna task come completato")
    complete_p.add_argument("id", type=int)

    args = parser.parse_args()

    if args.command == "add":
        add_task(" ".join(args.description), args.priority)
    elif args.command == "list":
        list_tasks()
    elif args.command == "done":
        complete_task(args.id)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
