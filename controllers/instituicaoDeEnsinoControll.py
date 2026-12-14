from flask import request
from sqlalchemy.exc import SQLAlchemyError
from helpers.logger import logger
from models.instituicaoensino import InstituicaoEnsinoSchema
from http import HTTPStatus
from marshmallow import ValidationError
from services.instEnsinoService import instEnsinoService
from models.paginacao import PaginacaoSchema
from models.cursos import CursoTecnicoSchema
from flask_restful import Resource

paginacao_schema = PaginacaoSchema()
instituicao_schema = InstituicaoEnsinoSchema()
instituicoes_schema = InstituicaoEnsinoSchema(many=True)
curso_tecnico_schema = CursoTecnicoSchema()


class InstituicoesResource(Resource):
    def get(self):
        try:
            logger.info("listando as insituições")
            paginacao = paginacao_schema.load(request.args)

            service = instEnsinoService()
            page = paginacao["page"]
            per_page = paginacao["per_page"]
            logger.info(f"Listando as Instituições de Ensino - página {page} com {per_page} registros")

            instituicoes = service.get_all(page, per_page)
            instituicoes["data"] = instituicoes_schema.dump(instituicoes["data"])

            logger.info("finalizando a listagem das insituições")
            return instituicoes, HTTPStatus.OK

        except ValidationError as err:
            return {"erro": "Parâmetros de paginação inválidos", "campos": err.messages}, HTTPStatus.BAD_REQUEST
        except SQLAlchemyError as err:
            logger.error(f"Erro no banco de dados: {err}")
            return {
                "mensagem": "Problema ao estabelecer a conexão"
            }, HTTPStatus.INTERNAL_SERVER_ERROR

    def post(self):
        try:
            logger.info("iniciando a criação da nova insituição")
            dados = instituicao_schema.load(request.get_json())

            Service = instEnsinoService()
            instituicao = Service.create_instituicao(dados)

            return instituicao_schema.dump(instituicao), HTTPStatus.CREATED

        except ValidationError as err:
            return {"erro": "Dados inválidos", "campos": err.messages}, HTTPStatus.BAD_REQUEST

        except SQLAlchemyError:
            return {
                "mensagem": "Problema ao estabelecer a conexão"
            }, HTTPStatus.INTERNAL_SERVER_ERROR


class InstituicaoResource(Resource):

    def get(self, id):
        try:
            logger.info(f"listando a insituição de ensino com ID: {id}")
            Service = instEnsinoService()
            instituicao = Service.get_by_id(id)
            if instituicao is None:
                return {
                    "mensagem": "Instituição de ensino não encontrada"
                }, HTTPStatus.NOT_FOUND
            logger.info(f"finalizando a Listagem da insituição de ensino com ID: {id}")

            return instituicao_schema.dump(instituicao), HTTPStatus.OK
        except SQLAlchemyError:
            return {
                "mensagem": "Problema ao estabelecer a conexão"
            }, HTTPStatus.INTERNAL_SERVER_ERROR

    def put(self, id):
        try:
            dados = request.get_json()
            if not dados:
                return {"erro": "Nenhum dado informado"}, HTTPStatus.BAD_REQUEST

            dados_validados = instituicao_schema.load(dados, partial=True)

            logger.info(f"iniciando atualização fo item ID: {id}")
            Service = instEnsinoService()
            instituicao = Service.update_instituicao(id, dados_validados)

            if instituicao is None:
                return {
                    "mensagem": "Instituição de ensino não encontrada"
                }, HTTPStatus.NOT_FOUND

            logger.info(f"finalizando atualização da instituição com ID: {id}")
            return instituicao_schema.dump(instituicao), HTTPStatus.OK

        except ValidationError as err:
            return {"erro": "Dados inválidos", "campos": err.messages}, HTTPStatus.BAD_REQUEST

        except SQLAlchemyError:
            return {
                "mensagem": "Problema ao estabelecer a conexão"
            }, HTTPStatus.INTERNAL_SERVER_ERROR

    def delete(self, id):
        try:
            logger.info(f"iniciando o delete, apagando com ID: {id}")
            Service = instEnsinoService()
            apagado = Service.delete_instituicao(id)

            if not apagado:
                return {
                    "mensagem": "Instituição de ensino não encontrada"
                }, HTTPStatus.NOT_FOUND

            return "", HTTPStatus.NO_CONTENT

        except SQLAlchemyError:
            return {
                "mensagem": "Problema ao estabelecer a conexão"
            }, HTTPStatus.INTERNAL_SERVER_ERROR


class InstituicoesIndicadoresResource(Resource):
    def get(self):
        try:
            co_uf = request.args.get("co_uf", type=int)
            if not co_uf:
                return {
                    "erro": "O parâmetro co_uf é obrigatório e deve ser um número inteiro"
                }, HTTPStatus.BAD_REQUEST

            logger.info(f"listando os indicadores de infraestrutura para a UF: {co_uf}")
            Service = instEnsinoService()
            indicadores = Service.get_indicadores_by_uf(co_uf)

            if indicadores is None:
                return {
                    "mensagem": "Nenhuma instituição encontrada para a UF informada"
                }, HTTPStatus.NOT_FOUND

            logger.info(f"finalizando a listagem dos indicadores da UF: {co_uf}")
            return indicadores, HTTPStatus.OK

        except SQLAlchemyError:
            return {
                "mensagem": "Problema ao estabelecer a conexão"
            }, HTTPStatus.INTERNAL_SERVER_ERROR