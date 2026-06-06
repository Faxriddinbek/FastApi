import logging
from typing import Any, Union
from sqlalchemy.exc import InvalidRequestError
from .models import Todo
from sqlalchemy import and_, or_
from sqlalchemy.orm import Session

object_type_hint = Todo
objects_type_hints = list[Todo]|list


class ORMBase:
    def __init__(self, model):
        self.model = model

    def get(self, db: Session, id: int) -> object_type_hint:
        return db.get(self.model, id)

    def create(self, db: Session, **object_data: dict):
        try:
            object_data = self.model(**object_data)# malumotlarni olib python obyect yaratiladi
            db.add(object_data)# Sessiya xotirasiga qo'shildi,  Hali DB ga yozilmagan!
            db.commit()# SQL query ga o'tiladi va DB ga yhoziladi
            db.refresh(object_data)# DB dan qayta o'qiladi id, create_at kabi qftomatik qiymat olinadi
            return object_data# yaratilgan todo qaytariladi

        except InvalidRequestError:#agar obyect allaqachon yozilgan bo'lsa chiqadi
            logging.info("Already added to the database.")

        except Exception as e:# boshqa istalgan xato bo'lsa konsolga chiqadi
            db.rollback()# <- (db.add() dagi sesiyani o'chiradi) o'zgarishlarni bekor qilish
            logging.error(f"An error occurred: {e}")
            raise  # xatoni yuqoriga uzat

    def update(self, db: Session, id: int, **updated_data):
        try:
            obj = db.query(self.model).get(id)# bu db dan id dagi objectni oladi

            if not obj:# topilmasa hatolik qaytaradi
                raise ValueError(f"User with ID {id} not found")

            # Update fields selectively
            for key, value in updated_data.items():# bu kelayotgan ma'lumotni kalit va qiymatini oladi
                if hasattr(obj, key):# obj qaysi model, key kelayotgan datani tabeli
                    #agar obj ni ichida key bo'lsa ishledi bo'masa tashab ketadi va oxiri True bo'ladi
                    setattr(obj, key, value) # shu obyectni update qiladi

            db.commit()# bu db ga saqledi
            return obj # yangilangan tudu qaytariladi

        except Exception as e:
            db.rollback()
            logging.error(f"An error occurred while updating user: {e}")
            raise# xatoni yuqoriga uzatadi. xatoni Qayerdan aniq ko'rsatadi

    def delete(self, db: Session, id: int) -> Any:
        try:
            obj = db.query(self.model).get(id)

            if obj is not None:# agar abyect bo'lsa
                db.delete(obj)
                db.commit()
                return True

        except Exception as e:
            logging.error(f"An error occurred: {e}")
            return False

    def all(self, db: Session):# modeldagi hamma objectlarni oladi
        return db.query(self.model).all()

    def filter(self, db: Session, **filters) -> objects_type_hints:
        try:
            query = db.query(self.model)

            # Build dynamic query based on filter keywords
            conditions = []
            for key, value in filters.items():
                if hasattr(self.model, key):  # Check for valid filter field
                    conditions.append(getattr(self.model, key) == value)  # Basic comparison

            if "logic" in filters and filters["logic"].lower() == "or":
                query = query.filter(or_(*conditions))  # Combine filters with OR (default)
            else:
                query = query.filter(and_(*conditions))  # Combine filters with AND

            return query.all()  # Fetch all filtered objects
        except Exception as e:
            logging.error(f"An error occurred while filtering users: {e}")
            raise  # Re-raise the exception for handling outside the function

    def count(self, db: Session) -> int:
        return db.query(self.model).count()

    def get_or_create(self, db: Session, **data) -> object_type_hint:
        get = self.get(db, data["id"])
        if get is None:
            return self.create(db, **data)
        else:
            return get

TodoDB = ORMBase(model=Todo)