from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# MySQL Connection
DATABASE_URL = "mysql+pymysql://root:root@localhost/school_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

# Table Model
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    age = Column(Integer)
    city = Column(String(100))

# Create Table
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Home API
@app.get("/")
def home():
    return {"message": "FastAPI MySQL Working"}

# Add Student
@app.post("/add-student")
def add_student(name: str, age: int, city: str):

    db = SessionLocal()

    student = Student(
        name=name,
        age=age,
        city=city
    )

    db.add(student)
    db.commit()

    return {"message": "Student Added"}

# Get Students
@app.get("/students")
def get_students():

    db = SessionLocal()

    students = db.query(Student).all()

    return students