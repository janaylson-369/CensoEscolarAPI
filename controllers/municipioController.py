from sqlalchemy.exc import SQLAlchemyError 
from helpers.logger import logger
from http import HTTPStatus
from services.municipioService import municipioService
from flask_restful import Resource


class MunicipioResumoResource(Resource):
    def get(self, id):
        try:
            logger.info(f"buscando resumo do município com código: {id}")
            service = municipioService()
            resumo = service.get_resumo(id)

            if resumo is None:
                return {
                    "mensagem": "Município não encontrado"
                }, HTTPStatus.NOT_FOUND

            logger.info(f"finalizando resumo do município com código: {id}")
            return resumo, HTTPStatus.OK

        except SQLAlchemyError:
            return {
                "mensagem": "Problema ao estabelecer a conexão"
            }, HTTPStatus.INTERNAL_SERVER_ERROR