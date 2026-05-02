# Task Manager API

## Features

* Create task
* Get all tasks
* Update task
* Delete task
* Redis caching

## Tech Stack

* Python
* FastAPI
* SQLAlchemy
* Redis
* Uvicorn

## How to Run

```bash
git clone https://github.com/Ram93169/task-manager-api
cd task-manager-api

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

## API Endpoints

GET /tasks → Get all tasks
POST /tasks → Create task
PUT /tasks/{id} → Update task
DELETE /tasks/{id} → Delete task

## Deployment

Hosted on AWS EC2
URL: http://13.210.149.156:9000

## Caching

First request → FROM DB
Next request → FROM CACHE

## Architecture

Client → FastAPI → Redis → Database

* FastAPI handles API requests
* Redis caches responses
* Database stores data


