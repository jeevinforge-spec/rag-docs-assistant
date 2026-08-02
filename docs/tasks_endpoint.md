# Tasks Endpoint

## Create a Task
POST /v1/tasks

Body:
{
  "title": "string (required)",
  "description": "string (optional)",
  "due_date": "ISO 8601 date (optional)",
  "priority": "low | medium | high (default: medium)"
}

Returns 201 Created with the new task object, including a generated `id`.

## Get a Task
GET /v1/tasks/{task_id}

Returns 200 OK with the task object, or 404 Not Found if the task 
does not exist.

## Update a Task
PATCH /v1/tasks/{task_id}

Accepts any subset of the fields from Create a Task. Returns 200 OK 
with the updated object.

## Delete a Task
DELETE /v1/tasks/{task_id}

Returns 204 No Content on success.