from sqlalchemy.exc import SQLAlchemyError 
from helpers.logger import logger
from http import HTTPStatus
from marshmallow import ValidationError
from services.InstituicaoEnsinoCursosService import instituicaoEnsinoCursosService
from models.cursos import  CursoTecnicoSchema
from flask_restful import Resource
from flask import request

curso_tecnico_schema = CursoTecnicoSchema(many=True)
curso_schema = CursoTecnicoSchema()


class InstituicaoCursosResource(Resource):
    def get(self, id):
            try:
                logger.info("listando os cursos técnicos")
                service = instituicaoEnsinoCursosService()
                cursos_tecnicos = service.get_cursos_by_instituicao(id)
                cursos_tecnicos = curso_tecnico_schema.dump(cursos_tecnicos)
    
                logger.info("finalizando a listagem dos cursos técnicos")
                return cursos_tecnicos, HTTPStatus.OK
            
            except ValidationError as err:
                    return {"erro": "Parâmetros inválidos", "campos": err.messages}, HTTPStatus.BAD_REQUEST
            except SQLAlchemyError:
                logger.error(f"Erro no banco de dados: {err}")
                return {
                    "mensagem": "Problema ao estabelecer a conexão"
                }, HTTPStatus.INTERNAL_SERVER_ERROR

    def post(self, id):
        try:
            logger.info("iniciando a criação do curso técnico")
            dados = curso_schema.load(request.get_json(), partial=("co_entidade",))

            service = instituicaoEnsinoCursosService()
            curso = service.create_curso(id, dados)

            if curso is None:
                return {
                    "mensagem": "Instituição de ensino não encontrada"
                }, HTTPStatus.NOT_FOUND

            return curso_schema.dump(curso), HTTPStatus.CREATED

        except ValidationError as err:
            return {"erro": "Dados inválidos", "campos": err.messages}, HTTPStatus.BAD_REQUEST
        except SQLAlchemyError:
            return {
                "mensagem": "Problema ao estabelecer a conexão"
            }, HTTPStatus.INTERNAL_SERVER_ERROR


class InstituicaoCursoResource(Resource):
    def put(self, id, curso_id):
        try:
            dados = request.get_json()
            if not dados:
                return {"erro": "Nenhum dado informado"}, HTTPStatus.BAD_REQUEST

            dados_validados = curso_schema.load(dados, partial=True)

            logger.info(f"iniciando atualização do curso ID: {curso_id}")
            service = instituicaoEnsinoCursosService()
            curso = service.update_curso(id, curso_id, dados_validados)

            if curso is None:
                return {
                    "mensagem": "Curso técnico não encontrado"
                }, HTTPStatus.NOT_FOUND

            logger.info(f"finalizando atualização do curso com ID: {curso_id}")
            return curso_schema.dump(curso), HTTPStatus.OK

        except ValidationError as err:
            return {"erro": "Dados inválidos", "campos": err.messages}, HTTPStatus.BAD_REQUEST
        except SQLAlchemyError:
            return {
                "mensagem": "Problema ao estabelecer a conexão"
            }, HTTPStatus.INTERNAL_SERVER_ERROR

    def delete(self, id, curso_id):
        try:
            logger.info(f"iniciando o delete, apagando curso com ID: {curso_id}")
            service = instituicaoEnsinoCursosService()
            apagado = service.delete_curso(id, curso_id)

            if not apagado:
                return {
                    "mensagem": "Curso técnico não encontrado"
                }, HTTPStatus.NOT_FOUND

            return "", HTTPStatus.NO_CONTENT

        except SQLAlchemyError:
            return {
                "mensagem": "Problema ao estabelecer a conexão"
            }, HTTPStatus.INTERNAL_SERVER_ERROR