from sqlalchemy import select, func
from sqlalchemy.exc import SQLAlchemyError
from helpers.logger import logger
from helpers.database import db
from models.municipio import Municipio
from models.instituicaoensino import InstituicaoEnsino


class MunicipioRepository():

    def getResumoByMunicipio(self, id):
        try:
            logger.info(f"buscando resumo do município ID: {id}")
            stmt_mun = (
                select(Municipio)
                .where(Municipio.co_municipio == id)
            )
            municipio = db.session.scalars(stmt_mun).first()

            if municipio is None:
                return None

            stmt_resumo = (
                select(
                    func.count(InstituicaoEnsino.id).label("qt_instituicao_ensino"),
                    func.coalesce(func.sum(InstituicaoEnsino.qt_matricula), 0).label("qt_matricula"),
                )
                .join(Municipio)
                .where(Municipio.co_municipio == id)
                .where(InstituicaoEnsino.deleted_at.is_(None))
            )
            row = db.session.execute(stmt_resumo).one()

            return {
                "qt_instituicao_ensino": int(row.qt_instituicao_ensino or 0),
                "qt_matricula": int(row.qt_matricula or 0),
            }
        except SQLAlchemyError:
            logger.error("Erro no processamento do resumo do município no Banco de Dados")
            db.session.rollback()
            raise