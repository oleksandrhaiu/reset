from sqlalchemy import Integer, Column, String
from sqlalchemy.orm import Mapped
from sqlalchemy.testing.schema import mapped_column

from apps.api.database import Base

class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True, index=True, nullable=False)
    email: Mapped[str] = mapped_column(String(255), nullable=False, index=True, unique=True)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)