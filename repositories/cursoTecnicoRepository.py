from sqlalchemy import select, func
from sqlalchemy.exc import SQLAlchemyError
from helpers.logger import logger
from helpers.database import db
from models.cursos import CursoTecnico
from models.instituicaoensino import InstituicaoEnsino

CAMPOS_EDITAVEIS = (
    "id_area_curso_profissional",
    "no_area_curso_profissional",
    "co_curso_educ_profissional",
    "no_curso_educ_profissional",
)


class CursoTecnicoRepository():

    def getCursosByInstituicao(self, id):
        try:
            logger.info(f"buscando cursos da instituição ID: {id}")
            stmt = (
                select(CursoTecnico)
                .join(InstituicaoEnsino, CursoTecnico.co_entidade == InstituicaoEnsino.co_entidade)
                .where(InstituicaoEnsino.id == id)
                .where(InstituicaoEnsino.deleted_at.is_(None))
                .where(CursoTecnico.deleted_at.is_(None))
                .order_by(CursoTecnico.id)
            )
            cursos = db.session.scalars(stmt).all()
            return cursos
        except SQLAlchemyError as err:
            logger.error(f"Erro no processamento dos dados dos cursos no Banco de Dados: {err}")
            db.session.rollback()
            raise

    def getCursoById(self, curso_id):
        try:
            stmt = (
                select(CursoTecnico)
                .where(CursoTecnico.id == curso_id)
                .where(CursoTecnico.deleted_at.is_(None))
            )
            curso = db.session.scalars(stmt).first()
            return curso
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def insertCurso(self, dados):
        try:
            curso = CursoTecnico(**dados)
            db.session.add(curso)
            db.session.commit()
            return curso
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def updateCurso(self, curso_id, dados):
        try:
            curso = self.getCursoById(curso_id)

            if curso is None:
                return None

            for campo in CAMPOS_EDITAVEIS:
                if campo in dados:
                    setattr(curso, campo, dados[campo])

            db.session.commit()
            return curso
        except SQLAlchemyError:
            db.session.rollback()
            raise
        
    def deleteCurso(self, curso_id):
        try:
            curso = self.getCursoById(curso_id)

            if curso is None:
                return False

            curso.deleted_at = func.current_timestamp()
            db.session.commit()
            return True
        except SQLAlchemyError:
            db.session.rollback()
            raise