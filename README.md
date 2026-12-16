# Job Portal (Django)

A job portal web app built with Django. Recruiters post jobs and review applicants, and job seekers apply and follow their application status.

## Features

- Registration and login with two roles: **Recruiter** and **Job Seeker**
- Recruiter profile (company, position, contact)
- Job seeker profile (contact, skills, resume upload)
- Recruiters create, edit and delete job posts (title, salary, position, openings, category, description)
- Job seekers view jobs and apply
- Recruiters see the applicants for each job and set a status: Pending, Shortlisted, Confirmed or Rejected
- Job seekers see all their applications in one list

## Tech stack

- Python, Django
- SQLite
- Django templates with Bootstrap

## Getting started

```bash
git clone https://github.com/mdshoaibhasan/Job_Portal.git
cd Job_Portal
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install django
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/, register, then log in.

Set `DJANGO_SECRET_KEY` in your environment before running in production (see `.env.example`). Without it, a development-only key is used. `migrate` creates a fresh `db.sqlite3`, which stays out of git.

## Project structure

```
Shoaib_Job_Portal/   Django project settings and URLs
Job_Portal_APP/      App: models, forms, views, templates
```

## Author

MD Shoaib Hasan ([@mdshoaibhasan](https://github.com/mdshoaibhasan))
