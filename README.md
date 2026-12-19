

# Python CLI Task Tracker

**A fast, lightweight command-line to-do list built with pure Python.**

![Python](https://shields.io)
![Dependencies](https://shields.io)
![Storage](https://shields.io)


##  Overview
**Python CLI Task Tracker** is a minimalist terminal application designed to organize daily tasks directly from the command line. Built using only Python's built-in standard library, it requires zero external installations and automatically persists tasks locally in `tasks.json`.

---

##  Key Features

| Feature | Description |
| :--- | :--- |
|  **View Tasks** | Displays a numbered task list with status indicators (`[✓]` or `[ ]`). |
|  **Add Tasks** | Quickly append new tasks with instant auto-save. |
|  **Mark Complete** | Check off finished tasks by entering their task number. |
|  **Delete Tasks** | Remove unwanted or completed items from your list. |
|  **JSON Persistence** | Automatically creates and updates `tasks.json` so tasks remain saved between sessions. |
|  **Error Handling** | Safely handles invalid menu inputs or out-of-range task numbers without crashing. |

---

## How to Run

### Prerequisites
* **Python 3.6+** installed on your system.
* No external libraries or `pip` packages needed.

### Steps
1. **Clone this repository:**
     git clone https://github.com
     cd YOUR-REPO-NAME

2. **Run the script:*
   python To-dolist.py

## Terminal Preview


1. View Tasks  2. Add Task  3. Mark Done  4. Delete Task  5. Exit
   Choose an option (1-5): 2
   Enter task description: Push Project1 to GitHub
   Task added!

1. View Tasks  2. Add Task  3. Mark Done  4. Delete Task  5. Exit
   Choose an option (1-5): 1

--- YOUR TASKS ---
1. [ ] Push Project1 to GitHub
------------------



##  Project Structure
Project1/
├── To-dolist.py   # Main CLI application and task logic
├── tasks.json     # Auto-generated JSON file storing task data
└── README.md      # Project documentation

## Future Roadmap
- [ ] Add due dates and priority levels
- [ ] Add color-coded terminal output
- [ ] Export task lists to CSV or Markdown
