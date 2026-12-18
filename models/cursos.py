from datetime import datetime
from typing import Optional
from marshmallow import Schema, fields, validate
from sqlalchemy import Integer, String, Boolean, DateTime, ForeignKey, func, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from helpers.database import db
from models.instituicaoensino import InstituicaoEnsino


class CursoTecnico(db.Model):
    __tablename__ = "tb_curso_tecnico"
    

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    co_entidade: Mapped[int] = mapped_column(Integer, ForeignKey("tb_instituicao_ensino.co_entidade"), nullable=False)
    id_area_curso_profissional: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    no_area_curso_profissional: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    co_curso_educ_profissional: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    no_curso_educ_profissional: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    deleted_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    created: Mapped[datetime] = mapped_column(DateTime, server_default=func.current_timestamp())
    
    instituicao: Mapped["InstituicaoEnsino"] = relationship()

    def __init__(
        self,
        id=None,
        co_entidade=None,
        id_area_curso_profissional=None,
        no_area_curso_profissional=None,
        co_curso_educ_profissional=None,
        no_curso_educ_profissional=None,
        ativo=True,
        created=None,
    ):
        self.id = id
        self.co_entidade = co_entidade
        self.id_area_curso_profissional = id_area_curso_profissional
        self.no_area_curso_profissional = no_area_curso_profissional
        self.co_curso_educ_profissional = co_curso_educ_profissional
        self.no_curso_educ_profissional = no_curso_educ_profissional
        self.ativo = ativo
        self.created = created


class CursoTecnicoSchema(Schema):
    id = fields.Int(dump_only=True)
    co_entidade = fields.Int(
        required=True,
        validate=validate.Range(min=10000000, max=99999999),
    )
    id_area_curso_profissional = fields.Int(
        allow_none=True,
        validate=validate.Range(min=1),
    )
    no_area_curso_profissional = fields.Str(
        allow_none=True,
        validate=validate.Length(min=2, max=255),
    )
    co_curso_educ_profissional = fields.Int(
        allow_none=True,
        validate=validate.Range(min=1),
    )
    no_curso_educ_profissional = fields.Str(
        allow_none=True,
        validate=validate.Length(min=2, max=255),
    )
    ativo = fields.Bool(dump_only=True)
    created = fields.DateTime(dump_only=True)