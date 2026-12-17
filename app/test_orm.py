from app.database import create_tables, engine
from sqlalchemy import inspect

print("Starting ORM test...")

create_tables()

inspector = inspect(engine)

print("Tables:", inspector.get_table_names())
print("Columns:", inspector.get_columns("students"))