#  Python Project Management CLI Tool

##  Overview
This project is a Python-based Command-Line Interface (CLI) application designed to manage users, projects, and tasks in a simulated multi-user project tracking system.

![alt text](image.png)   ![alt text](image-1.png)  ![alt text](image-2.png)

The application allows administrators to:
- Create and manage users
- Assign projects to users
- Add and track tasks within projects
- Mark tasks as complete
- Persist data locally using JSON
- Interact with the system via structured CLI commands

---

##  Features

###  User Management
- Add new users
- List all users

###  Project Management
- Assign projects to users
- List all projects
- Filter projects by user

###  Task Management
- Add tasks to projects
- Assign contributors to tasks
- Mark tasks as complete
- View tasks per project

###  Data Persistence
- Save data to a local JSON file
- Load data automatically on startup
- Handles missing or corrupted files

###  CLI Interface
- Built using `argparse`
- Supports multiple subcommands
- Provides helpful terminal feedback

---

##  Object-Oriented Design

This project uses OOP principles:

- **Inheritance**
  - `User` inherits from `Person`

- **Encapsulation**
  - Properties and setters validate inputs

- **Relationships**
  - One-to-many: `User -> Projects`
  - One-to-many: `Project -> Tasks`

- **Serialization**
  - `to_dict()` and `from_dict()` for JSON storage

---

## Technologies Used

- Python 3.10+
- `argparse` (CLI handling)
- `json` (data storage)
- `rich` (pretty CLI output)
- `pytest` (testing)

---

##  Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/penina26/project-tracker-cli
cd project-tracker-cli
```

### 2. Create and activate a virtual environment
```
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```
pip install -r requirements.txt

```
---
##  Usage

**Add a User** <br>
```
python main.py add-user "Penina Wanyama" "penina@example.com"

```

**List users** <br>
```
python main.py list-users
```

**Add a project** <br>
```
python main.py add-project 1 "Project Tracker CLI"

```

**List all projects** <br>

```
python -m main.py list-projects

```

**List projects for a specific user**
```
python main.py list-projects --user-id 1
```
**Add a task**

```
python main.py add-task 1 "Build CLI parser" --contributors "Penina,Brian"
```
**List tasks in a project**
```
python main.py list-tasks 1
```

**Mark a task as complete**
```
python main.py complete-task 1 1
```
---
##  Testing

Run tests using:

```
python -m pytest
```
---

##  Project Structure
```

project-tracker-cli/
│
├── app/
│ ├── cli.py
│ ├── storage.py
│ ├── utils.py
│ └── models/
│ ├── person.py
│ ├── user.py
│ ├── project.py
│ └── task.py
│
├── data/
│ └── db.json
│
├── tests/
│ ├── test_models.py
│ └── test_storage.py
│
├── main.py
├── requirements.txt
└── README.md

```
---

##  Future Improvements

- Edit and delete users/projects/tasks

- Add due dates to tasks

- Add search functionality

- Improve validation and logging

- Build a web interface (Flask or Django)

