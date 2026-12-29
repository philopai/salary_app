from sqlalchemy import create_engine, Column, Integer, Float, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class Record(Base):
    __tablename__ = 'records'
    id = Column(Integer, primary_key=True)
    grade = Column(Integer)
    year = Column(Integer)
    working_days = Column(Integer)
    worked_days = Column(Integer)
    oklad = Column(Float)
    salary = Column(Float)
    bonus = Column(Boolean)
engine = create_engine('sqlite:///harvest.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()  # глобальная сессия (нужна для тестов)