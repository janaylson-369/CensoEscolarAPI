from sqlalchemy import select, func
from sqlalchemy.exc import SQLAlchemyError
from helpers.logger import logger
from helpers.database import db
from models.instituicaoensino import InstituicaoEnsino
from models.uf import UF
from models.municipio import Municipio

CAMPOS_EDITAVEIS = (
    "no_entidade",
    "co_entidade",
    "co_uf",
    "co_municipio",
    "nu_ano_censo",
    "qt_matricula",
    "is_internet",
    "is_biblioteca",
    "is_laboratorio_informatica",
    "is_quadra_esportes",
    "is_acessibilidade",
    "is_agua_potavel",
    "is_esgoto",
)


class InstituicaoEnsinoRepository():

    def getInstituicao(self, id):
        try:
            stmt = (
                select(InstituicaoEnsino)
                .where(InstituicaoEnsino.id == id)
                .where(InstituicaoEnsino.deleted_at.is_(None))
            )
            instituicao = db.session.scalars(stmt).first()
            return instituicao
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def getAllInstituicoes(self, limit, offset):
        try:
            logger.info("recuperando a conexão com o Banco de dados")
            stmt = (
                select(InstituicaoEnsino)
                .where(InstituicaoEnsino.deleted_at.is_(None))
                .order_by(InstituicaoEnsino.id)
                .limit(limit)
                .offset(offset)
            )
            instituicoes = db.session.scalars(stmt).all()
            return instituicoes
        except SQLAlchemyError:
            logger.error("Erro no processamento dos dados no Banco de Dados")
            db.session.rollback()
            raise

    def countInstituicoes(self):
        try:
            stmt = (
                select(func.count(InstituicaoEnsino.id))
                .where(InstituicaoEnsino.deleted_at.is_(None))
            )
            total = db.session.scalar(stmt)
            return total
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def insertInstituicao(self, dados):
        try:
            instituicao = InstituicaoEnsino(**dados)
            db.session.add(instituicao)
            db.session.commit()
            return instituicao
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def atualizarInstituicao(self, id, dados):
        try:
            instituicao = self.getInstituicao(id)

            if instituicao is None:
                return None

            for campo in CAMPOS_EDITAVEIS:
                if campo in dados:
                    setattr(instituicao, campo, dados[campo])

            db.session.commit()
            return instituicao
        except SQLAlchemyError:
            db.session.rollback()
            raise
        
    def deleteInstituicao(self, id):
        try:
            instituicao = self.getInstituicao(id)

            if instituicao is None:
                return False

            instituicao.deleted_at = func.current_timestamp()
            db.session.commit()
            return True
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def getIndicadoresByUf(self, co_uf):
        try:
            logger.info(f"buscando indicadores de infraestrutura da UF: {co_uf}")
            stmt = (
                select(
                    func.count(InstituicaoEnsino.id),
                    func.coalesce(func.sum(InstituicaoEnsino.is_internet), 0),
                    func.coalesce(func.sum(InstituicaoEnsino.is_biblioteca), 0),
                    func.coalesce(func.sum(InstituicaoEnsino.is_laboratorio_informatica), 0),
                    func.coalesce(func.sum(InstituicaoEnsino.is_quadra_esportes), 0),
                    func.coalesce(func.sum(InstituicaoEnsino.is_acessibilidade), 0),
                    func.coalesce(func.sum(InstituicaoEnsino.is_agua_potavel), 0),
                    func.coalesce(func.sum(InstituicaoEnsino.is_esgoto), 0),
                )
                .where(InstituicaoEnsino.co_uf == co_uf)
                .where(InstituicaoEnsino.deleted_at.is_(None))
            )
            (total,internet,biblioteca,lab_informatica,quadra_esportes,acessibilidade,agua_potavel,esgoto,) = db.session.execute(stmt).one()

            if total == 0:
                return None

            return {"qt_instituicao_ensino": int(total),"qt_internet": int(internet),"qt_biblioteca": int(biblioteca),
                "qt_lab_informatica": int(lab_informatica),"qt_quadra_esportes": int(quadra_esportes),
                "qt_acessibilidade": int(acessibilidade),"qt_agua_potavel": int(agua_potavel),"qt_esgoto": int(esgoto),
            }
        except SQLAlchemyError:
            logger.error("Erro no processamento dos indicadores da UF no Banco de Dados")
            db.session.rollback()
            raise