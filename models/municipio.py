from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from helpers.database import db


class Municipio(db.Model):
    __tablename__ = "tb_municipio"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    co_municipio: Mapped[int] = mapped_column(Integer, unique=True, nullable=False)
    co_uf: Mapped[int] = mapped_column(Integer, nullable=False)
    no_municipio: Mapped[str] = mapped_column(String(255), nullable=False)