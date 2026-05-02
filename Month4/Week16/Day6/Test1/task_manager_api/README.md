# Task Manager API

## Description

A simple backend API to manage tasks.
Users can create, view, update, and delete tasks.

## Features

* Create Task
* Get All Tasks
* Update Task
* Delete Task

## Tech Stack

* Python
* FastAPI
* Uvicorn
* AWS EC2
* Locust (Load Testing)

## API Endpoints

### GET /tasks

Get all tasks

### POST /tasks

Create a new task

### PUT /tasks/{id}

Update a task

### DELETE /tasks/{id}

Delete a task

## Load Testing

* Users: 10
* Requests/sec: ~70
* Average Response Time: ~140 ms
* Failures: 0%

## Live API

http://13.210.149.156:9000

