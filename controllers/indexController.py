
from http import HTTPStatus
from flask_restful import Resource

class IndexResource(Resource):
    def get(self):
        return {"versao": "0.0.1"}, HTTPStatus.OK


class HealthResource(Resource):
    def get(self):
        return {"health": "ok"}, HTTPStatus.OK
