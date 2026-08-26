import os
import psycopg2

from repository import TaskRepository


class PostgresTaskRepository(TaskRepository):

    def __init__(self):
        self.database_url = os.getenv("DATABASE_URL")

    def get_connection(self):
        return psycopg2.connect(self.database_url)

    def get_all(self):
        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT id, title, description, completed
                    FROM tasks
                    ORDER BY id
                """)

                rows = cursor.fetchall()

                return [
                    {
                        "id": row[0],
                        "title": row[1],
                        "description": row[2],
                        "completed": row[3]
                    }
                    for row in rows
                ]
        finally:
            connection.close()

    def get_by_id(self, task_id: int):
        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT id, title, description, completed
                    FROM tasks
                    WHERE id = %s
                """, (task_id,))

                row = cursor.fetchone()

                if row is None:
                    return None

                return {
                    "id": row[0],
                    "title": row[1],
                    "description": row[2],
                    "completed": row[3]
                }
        finally:
            connection.close()

    def create(self, title: str, description: str, completed: bool):
        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO tasks (title, description, completed)
                    VALUES (%s, %s, %s)
                    RETURNING id, title, description, completed
                """, (title, description, completed))

                row = cursor.fetchone()
                connection.commit()

                return {
                    "id": row[0],
                    "title": row[1],
                    "description": row[2],
                    "completed": row[3]
                }
        finally:
            connection.close()

    def update(
        self,
        task_id: int,
        title: str,
        description: str,
        completed: bool
    ):
        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                cursor.execute("""
                    SELECT id
                    FROM tasks
                    WHERE id = %s
                """, (task_id,))

                if cursor.fetchone() is None:
                    return None

                cursor.execute("""
                    UPDATE tasks
                    SET title = %s,
                        description = %s,
                        completed = %s
                    WHERE id = %s
                    RETURNING id, title, description, completed
                """, (
                    title,
                    description,
                    completed,
                    task_id
                ))

                row = cursor.fetchone()
                connection.commit()

                return {
                    "id": row[0],
                    "title": row[1],
                    "description": row[2],
                    "completed": row[3]
                }
        finally:
            connection.close()

    def delete(self, task_id: int):
        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                cursor.execute("""
                    SELECT id, title, description, completed
                    FROM tasks
                    WHERE id = %s
                """, (task_id,))

                row = cursor.fetchone()

                if row is None:
                    return None

                cursor.execute("""
                    DELETE FROM tasks
                    WHERE id = %s
                """, (task_id,))

                connection.commit()

                return {
                    "id": row[0],
                    "title": row[1],
                    "description": row[2],
                    "completed": row[3]
                }
        finally:
            connection.close()