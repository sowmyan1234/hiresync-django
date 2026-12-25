# HireSync - Job Portal

A full-stack job portal built with Django where recruiters post jobs and job seekers apply and track application status.

## Features
- User registration with role selection (Job Seeker / Recruiter)
- Login and logout authentication
- Recruiters can post, edit, and delete jobs
- Job seekers can search jobs by title, company, or location
- Job detail page for every job
- Apply for jobs with duplicate-application prevention
- My Applications page with live status tracking
- Recruiters can shortlist or reject applicants

## Tech Stack
- Python, Django
- HTML, CSS
- SQLite
- Git and GitHub

## Run Locally
```bash
pip install django
python manage.py migrate
python manage.py runserver
```
Then open http://127.0.0.1:8000/