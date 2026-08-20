from sqlalchemy import create_engine

engine=create_engine("postgresql://admin:admin123@postgres:5432/ragdb")

connection=engine.connect()

print("Database Connected")
