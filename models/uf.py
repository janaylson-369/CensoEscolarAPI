from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from helpers.database import db


class UF(db.Model):
    __tablename__ = "tb_uf"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    co_uf: Mapped[int] = mapped_column(Integer, unique=True, nullable=False)
    no_uf: Mapped[str] = mapped_column(String(100), nullable=False)