from argparse import ArgumentParser
from dateutil import parser as dateparser
from storage.json_store import JsonStore
from models.user import User
from models.project import Project
from models.task import Task
import os

os.makedirs("data", exist_ok=True)
store = JsonStore("data/db.json")

def print_users(users):
    print("Users")
    print("Name\tEmail")
    for u in users:
        print(f"{u['name']}\t{u['email']}")

def print_projects(projects):
    print("Projects")
    print("Title\tDescription\tDue Date\tOwner (email)")
    for p in projects:
        title = p.get("title", "")
        desc = p.get("description", "")
        due = p.get("due_date", "")
        owner = p.get("owner_email", "")
        print(f"{title}\t{desc}\t{due}\t{owner}")

def print_tasks(tasks):
    print("Tasks")
    print("Title\tStatus\tAssigned To")
    for t in tasks:
        title = t.get("title", "")
        status = t.get("status", "pending")
        assigned = t.get("assigned_to", "")
        print(f"{title}\t{status}\t{assigned}")

def ensure_db():
    data = store.load()
    if "users" not in data: data["users"] = []
    if "projects" not in data: data["projects"] = []
    if "tasks" not in data: data["tasks"] = []
    return data

def save_db(data):
    store.save(data)

def find_user(data, email_or_name):
    target = email_or_name.lower()
    for u in data["users"]:
        if u["email"].lower() == target or u["name"].lower() == target:
            return u
    return None

def find_project(data, title):
    target = title.lower()
    for p in data["projects"]:
        if p["title"].lower() == target:
            return p
    return None

def cmd_add_user(args):
    data = ensure_db()
    if find_user(data, args.email):
        print("User already exists")
        return 0
    u = User(args.name, args.email)
    data["users"].append(u.to_dict())
    save_db(data)
    print("User added")

def cmd_list_users(args):
    data = ensure_db()
    print_users(data["users"])

def cmd_add_project(args):
    data = ensure_db()
    owner = find_user(data, args.user)
    if not owner:
        print("User not found")
        return
    try:
        due = dateparser.parse(args.due_date).date().isoformat() if args.due_date else ""
    except Exception:
        print("Invalid date")
        return
    p = Project(args.title, owner["email"], args.description or "", due)
    data["projects"].append(p.to_dict())
    save_db(data)
    print("Project added")

def cmd_list_projects(args):
    data = ensure_db()
    if args.user:
        user = find_user(data, args.user)
        if not user:
            print("User not found")
            return
        projects = [p for p in data["projects"] if p["owner_email"].lower() == user["email"].lower()]
    else:
        projects = data["projects"]
    print_projects(projects)

def cmd_add_task(args):
    data = ensure_db()
    proj = find_project(data, args.project)
    if not proj:
        print("Project not found")
        return
    if args.assigned_to:
        user = find_user(data, args.assigned_to)
        if not user:
            print("Assigned user not found")
            return
    t = Task(args.title, "pending", args.assigned_to or "")
    t_dict = t.to_dict()
    data["tasks"].append({**t_dict, "project_title": proj["title"]})
    save_db(data)
    print("Task added")

def cmd_list_tasks(args):
    data = ensure_db()
    proj = find_project(data, args.project)
    if not proj:
        print("Project not found")
        return
    tasks = [t for t in data["tasks"] if t.get("project_title", "").lower() == proj["title"].lower()]
    print_tasks(tasks)

def cmd_complete_task(args):
    data = ensure_db()
    proj = find_project(data, args.project)
    if not proj:
        print("Project not found")
        return
    found = False
    for t in data["tasks"]:
        if t.get("project_title", "").lower() == proj["title"].lower() and t["title"].lower() == args.title.lower():
            t["status"] = "complete"
            found = True
            break
    if not found:
        print("Task not found")
        return
    save_db(data)
    print("Task completed")

def build_parser():
    p = ArgumentParser(prog="project-cli", description="Simple Project Management CLI")
    sub = p.add_subparsers(dest="cmd")

    s = sub.add_parser("add-user", help="Add a user")
    s.add_argument("--name", required=True)
    s.add_argument("--email", required=True)
    s.set_defaults(func=cmd_add_user)

    s = sub.add_parser("list-users", help="List users")
    s.set_defaults(func=cmd_list_users)

    s = sub.add_parser("add-project", help="Add a project for a user")
    s.add_argument("--user", required=True, help="Owner email or name")
    s.add_argument("--title", required=True)
    s.add_argument("--description", default="")
    s.add_argument("--due-date", default="")
    s.set_defaults(func=cmd_add_project)

    s = sub.add_parser("list-projects", help="List projects (optionally for a user)")
    s.add_argument("--user", help="Owner email or name")
    s.set_defaults(func=cmd_list_projects)

    s = sub.add_parser("add-task", help="Add a task to a project")
    s.add_argument("--project", required=True)
    s.add_argument("--title", required=True)
    s.add_argument("--assigned-to", default="")
    s.set_defaults(func=cmd_add_task)

    s = sub.add_parser("list-tasks", help="List tasks for a project")
    s.add_argument("--project", required=True)
    s.set_defaults(func=cmd_list_tasks)

    s = sub.add_parser("complete-task", help="Mark a task complete for a project")
    s.add_argument("--project", required=True)
    s.add_argument("--title", required=True)
    s.set_defaults(func=cmd_complete_task)

    return p

def main():
    parser = build_parser()
    args = parser.parse_args()
    if not hasattr(args, "func"):
        parser.print_help()
        return
    args.func(args)

if __name__ == "__main__":
    main()
