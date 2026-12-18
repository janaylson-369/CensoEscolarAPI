from datetime import datetime
from typing import Optional
from marshmallow import Schema, fields, validate
from sqlalchemy import Integer, String, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from helpers.database import db
from models.municipio import Municipio


class InstituicaoEnsino(db.Model):

    __tablename__ = "tb_instituicao_ensino"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    co_entidade: Mapped[int] = mapped_column(Integer, unique=True, nullable=False)
    nu_ano_censo: Mapped[int] = mapped_column(Integer, nullable=False)
    no_entidade: Mapped[str] = mapped_column(String(255), nullable=False)
    co_uf: Mapped[int] = mapped_column(Integer, nullable=False)
    sg_uf: Mapped[str] = mapped_column(String(2), nullable=False)
    no_uf: Mapped[str] = mapped_column(String(255), nullable=False)
    co_municipio: Mapped[int] = mapped_column(Integer, ForeignKey("tb_municipio.co_municipio"), nullable=False)
    no_municipio: Mapped[str] = mapped_column(String(255), nullable=False)
    qt_mat_bas: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_inf: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_fund: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_med: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_prof: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_eja: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_esp: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_matricula: Mapped[int] = mapped_column(Integer, default=0 )
    is_internet: Mapped[int] = mapped_column(Integer, default=0 )
    is_biblioteca: Mapped[int] = mapped_column(Integer, default=0 )
    is_laboratorio_informatica: Mapped[int] = mapped_column(Integer, default=0 )
    is_quadra_esportes: Mapped[int] = mapped_column(Integer, default=0 )
    is_acessibilidade: Mapped[int] = mapped_column(Integer, default=0 )
    is_agua_potavel: Mapped[int] = mapped_column(Integer, default=0 )
    is_esgoto: Mapped[int] = mapped_column(Integer, default=0 )
    created: Mapped[datetime] = mapped_column(
        "created", DateTime, nullable=False, server_default=func.current_timestamp()
    )
    deleted_at: Mapped[Optional[datetime]] = mapped_column(
        "deleted_at", DateTime, nullable=True)

    municipio: Mapped["Municipio"] = relationship()
    
    def __init__(
        self,
        no_entidade,
        co_entidade,
        no_uf,
        sg_uf,
        co_uf,
        no_municipio,
        co_municipio,
        nu_ano_censo,
        qt_mat_bas,
        qt_mat_inf,
        qt_mat_fund,
        qt_mat_med,
        qt_mat_prof,
        qt_mat_eja,
        qt_mat_esp,
        qt_matricula=None,
        is_internet=0,
        is_biblioteca=0,
        is_laboratorio_informatica=0,
        is_quadra_esportes=0,
        is_acessibilidade=0,
        is_agua_potavel=0,
        is_esgoto=0,
        id=None,
        created=None,
        deleted_at=None
    ):
        self.id = id
        self.no_entidade = no_entidade
        self.co_entidade = int(co_entidade)
        self.no_uf = no_uf
        self.sg_uf = sg_uf
        self.co_uf = co_uf
        self.no_municipio = no_municipio
        self.co_municipio = co_municipio
        self.nu_ano_censo = nu_ano_censo
        self.qt_mat_bas = qt_mat_bas
        self.qt_mat_inf = qt_mat_inf
        self.qt_mat_fund = qt_mat_fund
        self.qt_mat_med = qt_mat_med
        self.qt_mat_prof = qt_mat_prof
        self.qt_mat_eja = qt_mat_eja
        self.qt_mat_esp = qt_mat_esp
        self.qt_matricula = qt_matricula if qt_matricula is not None else qt_mat_bas
        self.is_internet = is_internet
        self.is_biblioteca = is_biblioteca
        self.is_laboratorio_informatica = is_laboratorio_informatica
        self.is_quadra_esportes = is_quadra_esportes
        self.is_acessibilidade = is_acessibilidade
        self.is_agua_potavel = is_agua_potavel
        self.is_esgoto = is_esgoto
        if isinstance(created, str):
            created = datetime.fromisoformat(created)
        self.created = created
        self.deleted_at = deleted_at


class InstituicaoEnsinoSchema(Schema):
    id = fields.Int(dump_only=True)
    no_entidade = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )
    co_entidade = fields.Str(
        required=True,
        validate=validate.Length(min=1)
    )
    no_uf = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )
    sg_uf = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=2)
    )
    co_uf = fields.Int(required=True)
    no_municipio = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )
    co_municipio = fields.Int(required=True)
    nu_ano_censo = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )
    qt_mat_bas = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )
    qt_mat_inf = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )
    qt_mat_fund = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )
    qt_mat_med = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )
    qt_mat_prof = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )
    qt_mat_eja = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )
    qt_mat_esp = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )
    qt_matricula = fields.Int(
        load_default=0,
        validate=validate.Range(min=0)
    )
    is_internet = fields.Int(
        load_default=0,
        validate=validate.OneOf([0, 1])
    )
    is_biblioteca = fields.Int(
        load_default=0,
        validate=validate.OneOf([0, 1])
    )
    is_laboratorio_informatica = fields.Int(
        load_default=0,
        validate=validate.OneOf([0, 1])
    )
    is_quadra_esportes = fields.Int(
        load_default=0,
        validate=validate.OneOf([0, 1])
    )
    is_acessibilidade = fields.Int(
        load_default=0,
        validate=validate.OneOf([0, 1])
    )
    is_agua_potavel = fields.Int(
        load_default=0,
        validate=validate.OneOf([0, 1])
    )
    is_esgoto = fields.Int(
        load_default=0,
        validate=validate.OneOf([0, 1])
    )
    created = fields.DateTime(
        dump_only=True)