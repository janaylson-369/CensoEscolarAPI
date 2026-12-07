from psycopg2 import DatabaseError
from helpers.logger import logger
from http import HTTPStatus
from marshmallow import ValidationError
from services.InstituicaoEnsinoCursosService import instituicaoEnsinoCursosService
from models.cursos import  CursoTecnicoSchema
from flask_restful import Resource

curso_tecnico_schema = CursoTecnicoSchema()


class InstituicaoCursosResource(Resource):
    def get(self, id):
            try:
                logger.info("listando os cursos técnicos")
                service = instituicaoEnsinoCursosService()
                cursos_tecnicos = service.get_cursos_by_instituicao(id)
                cursos_tecnicos = curso_tecnico_schema.dump(cursos_tecnicos, many=True)
    
                logger.info("finalizando a listagem dos cursos técnicos")
                return cursos_tecnicos, HTTPStatus.OK
            
            except ValidationError as err:
                    return {"erro": "Parâmetros inválidos", "campos": err.messages}, HTTPStatus.BAD_REQUEST
            except DatabaseError:
                logger.error(f"Erro no banco de dados: {err}")
                return {
                    "mensagem": "Problema ao estabelecer a conexão"
                }, HTTPStatus.INTERNAL_SERVER_ERROR