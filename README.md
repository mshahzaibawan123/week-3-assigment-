# Task CRUD API with PostgreSQL and Docker

A Task Management API built with FastAPI and PostgreSQL, running together with Docker Compose.

## Project Description

This project is a CRUD API for managing tasks.

In the previous version, tasks were stored using SQLite. For this version, PostgreSQL is used as the real database and runs inside Docker.

The application and database can be started together with one command:

```bash
docker compose up
```

PostgreSQL data is stored in a Docker volume so that task data survives container restarts.

## Technologies Used

* Python
* FastAPI
* PostgreSQL
* Docker
* Docker Compose
* Pydantic
* Uvicorn
* psycopg2
* python-dotenv

## Architecture

The project uses a layered architecture.

```text
FastAPI Routes
      |
      v
Task Service
      |
      v
Task Repository Interface
      |
      v
PostgreSQL Repository
      |
      v
PostgreSQL
```

The service and API routes were kept unchanged while the storage implementation was switched from the previous storage system to PostgreSQL.

This demonstrates that the storage layer can be replaced without changing the service or route layer.

## Database

PostgreSQL runs inside Docker using the official PostgreSQL image.

The database is:

```text
Database: tasks
Username: postgres
```

The database connection string is stored in `.env` and is not committed to Git.

Example:

```env
DATABASE_URL=postgresql://postgres:postgres@db:5432/tasks
```

A committed `.env.example` file is provided as a template.

## Database Table

The `tasks` table is created using `init.sql`.

The table contains:

* `id` — Primary key
* `title` — Task title
* `description` — Task description
* `completed` — Task completion status

The SQL table definition is executed when PostgreSQL initializes a new database volume.

## Docker Volume and Persistence

PostgreSQL uses a named Docker volume:

```text
postgres_data
```

The volume stores the PostgreSQL database files outside the database container.

This means database data remains available when the PostgreSQL container is stopped and recreated.

## Repository

The PostgreSQL repository implements the same repository interface used by the application.

The application no longer depends directly on SQLite.

The service and API routes were not changed when switching the storage implementation to PostgreSQL.

This demonstrates the benefit of the project's layered architecture.

## API Endpoints

| Method | Endpoint           | Description                   |
| ------ | ------------------ | ----------------------------- |
| GET    | `/`                | Check that the API is running |
| GET    | `/health`          | Health check                  |
| GET    | `/tasks`           | Get all tasks                 |
| GET    | `/tasks/{task_id}` | Get one task                  |
| POST   | `/tasks`           | Create a task                 |
| PUT    | `/tasks/{task_id}` | Update a task                 |
| DELETE | `/tasks/{task_id}` | Delete a task                 |

## How to Run

### 1. Start Docker Desktop

Make sure Docker Desktop is running.

### 2. Start the application and database

From the project directory, run:

```bash
docker compose up --build
```

Docker Compose starts:

* FastAPI application
* PostgreSQL database

The API is available at:

```text
http://localhost:8000
```

Swagger API documentation is available at:

```text
http://localhost:8000/docs
```

### 3. Stop the application

Press `Ctrl + C` and then run:

```bash
docker compose down
```

Do not use `docker compose down -v` if you want to keep the PostgreSQL data.

## Persistence Test

Persistence was tested using the following procedure:

1. Started the application and PostgreSQL with Docker Compose.
2. Checked the `/tasks` endpoint.
3. Confirmed that task rows existed in PostgreSQL.
4. Stopped the Docker Compose stack.
5. Ran `docker compose down`.
6. Started the stack again using `docker compose up`.
7. Checked `/tasks` again.
8. The same task rows were still present.

For example, the following task was present before and after the restart:

```text
ID: 4
Title: Test Database Task
Description: Testing SQLite persistence
```

The task remained available after restarting the application and PostgreSQL container.

This proves that the PostgreSQL Docker volume is persisting the database data.

> Note: The description of the existing test row still contains the words "SQLite persistence" because it was created during the previous SQLite version. The current database used by the application is PostgreSQL.

## Environment Variables

The database connection string is stored in `.env`.

The `.env` file is gitignored so that local environment configuration is not committed.

`.env.example` is committed to show the required environment variable without exposing personal or environment-specific configuration.

## Project Files

Important project files include:

```text
main.py
service.py
repository.py
postgres_repository.py
database.py
init.sql
Dockerfile
docker-compose.yml
requirements.txt
.env
.env.example
.gitignore
```

## Assignment Requirements

| Requirement                                 | Status    |
| ------------------------------------------- | --------- |
| PostgreSQL runs in Docker                   | Completed |
| PostgreSQL uses a persistent volume         | Completed |
| Connection string stored in `.env`          | Completed |
| `.env` is gitignored                        | Completed |
| `.env.example` committed                    | Completed |
| Table created with SQL file                 | Completed |
| PostgreSQL repository implemented           | Completed |
| Service and routes unchanged                | Completed |
| App + database start with Docker Compose    | Completed |
| Persistence tested across container restart | Completed |

## Conclusion

The project now uses PostgreSQL as its real persistent database instead of SQLite.

Docker Compose starts the complete local stack, and the PostgreSQL Docker volume ensures that task data survives container restarts.

The repository layer allows the storage implementation to be changed without changing the service and API route layers.
