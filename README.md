# TODO_list

This project is a Task Management System built with Django, allowing to manage tasks and track progress. 
It includes task and tag.

## Getting started

Python 3 must be already installed

1. Clone repository

```shell
git clone https://github.com/MaksymBus/todo_list.git
```

2. Create and activate .venv environment

```shell
python -m venv venv
```
on Windows
```shell
venv\Scripts\activate
```
on macOS
```shell
source venv/bin/activate
```

3. Install requirements.txt 

```shell
pip install -r requirements.txt
```

4. Make migrations

```shell
python manage.py makemigrations
python manage.py migrate
```

5. Load fixtures (Optional, but recommended)

```shell
python manage.py loaddata todo_list_db_data.json
```

6. Create superuser

```shell
python manage.py createsuperuser
```

7. Run server

```shell
python manage.py runserver # http://127.0.0.1:8000/
```


## Features

Tasks:
* Creating
* Updating
* Deleting
* Change the state of the task

Tags:
* Creating
* Updating
* Deleting

## Built with

Technologies used in the project:

*   Backend: Django (Python)
*   Database: SQLite
*   Styles: Bootstrap 4

## Demo

![Website Interface](static/img/home1.png)
![Website Interface](static/img/home2.png)
![Website Interface](static/img/create_task.png)
![Website Interface](static/img/update_task.png)
![Website Interface](static/img/delete_task.png)
![Website Interface](static/img/tags.png)
![Website Interface](static/img/create_tag.png)
![Website Interface](static/img/update_tag.png)
![Website Interface](static/img/delete_tag.png)
