from sqlalchemy import Column, Integer, String, Boolean
from .config import Base
""" Bu DRF dagi model """

class Todo(Base):
    __tablename__ = "todo" #bu db da jadval nomi

    id = Column(Integer, primary_key=True)# Colimn =>  Jadval ustunini bildiradi
    title = Column(String, index=True)#
    description = Column(String, index=True, nullable=True)
    done = Column(Boolean, default=False)