# TaskStudio

A role-based, aesthetic task management web portal built with **Django** and **Django REST Framework**. Inspired by monday.com, it organizes work into colorful groups with customizable themes and isolated personal workspaces.

## Features
- **Workspaces & Boards:** Manage tasks inside grouped boards with status, priority, and due-date controls.
- **Multiple Views:** Switch between board and Kanban views with progress tracking.
- **Customization:** Light/dark themes and background wallpapers.
- **Built-in Focus Tool:** 25-minute study timer.
- **User Accounts:** Login and registration for isolated personal workspaces.

## Tech Stack
- **Backend:** Python, Django, Django REST Framework
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite (local)

## Local Setup
```bash
git clone [https://github.com/Raksha-Yadav/TaskStudio.git](https://github.com/Raksha-Yadav/TaskStudio.git)
cd TaskStudio
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
