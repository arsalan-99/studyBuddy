# StudyBuddy

StudyBuddy is a topic based study room app where people can chat with each others, create rooms and search discussions. I built this project from while learning Django, Django REST Framework, and Tailwind CSS to practice turning backend concepts into a working web app.

## Preview

### Home
![Home page](home.png)

### Room
![Room page](room.png)

## What it does

- Lets users sign up, log in, and log out with flash error messages on invalid login
- Supports creating, viewing, editing, and deleting study rooms
- Restricts editing and deleting so only the room host or message author can modify their own posts
- Searches rooms across topic names, room titles, and descriptions
- Allows logged-in users to post and delete messages inside any room
- Exposes JSON endpoints (`/api/`, `/api/rooms/`, `/api/rooms/<id>/`) using Django REST Framework

## Run locally

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```