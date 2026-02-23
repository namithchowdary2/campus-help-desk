# Campus Help Desk System

> A centralized web-based platform to manage student queries,
> complaints, and support requests efficiently.

------------------------------------------------------------------------

##  Overview

The **Campus Help Desk System** is designed to simplify communication
between students and campus administration.\
It allows users to raise issues, track their status, and ensures timely
resolution through an organized ticketing workflow.

------------------------------------------------------------------------

##  Key Features

-   📝 Submit complaints / support tickets\
-   📊 Track real-time status of requests\
-   🔐 User authentication system\
-   🧑‍💼 Admin panel for managing issues\
-   ⚡ Fast and simple UI

------------------------------------------------------------------------

## 🛠️ Tech Stack

-   Backend: Django (Python)
-   Frontend: HTML, CSS
-   Database: SQLite
-   Caching: Redis (optional)

------------------------------------------------------------------------

## 📂 Project Structure

campus-help-desk/ │── ticket/ │── templates/ │── static/ │── manage.py
│── db.sqlite3 │── requirements.txt

------------------------------------------------------------------------

## ⚙️ Setup Instructions

1.  Clone the repository\
    git clone https://github.com/namithchowdary2/campus-help-desk.git

2.  Create virtual environment\
    python -m venv env\
    env`\Scripts`{=tex}`\activate  `{=tex}

3.  Install dependencies\
    pip install -r requirements.txt

4.  Apply migrations\
    python manage.py migrate

5.  Run server\
    python manage.py runserver

------------------------------------------------------------------------

## ⚠️ Notes

-   Redis is optional\
-   Do NOT upload env folder\
-   Make sure Python is installed

------------------------------------------------------------------------

## 👨‍💻 Author

Namith Chowdary\
https://github.com/namithchowdary2

------------------------------------------------------------------------

⭐ Give it a star if you like it!
