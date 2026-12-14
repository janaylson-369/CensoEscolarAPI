from flask_restful import Api

from controllers.indexController import IndexResource, HealthResource
from controllers.instituicaoDeEnsinoControll import (InstituicoesResource,InstituicaoResource,InstituicoesIndicadoresResource,)
from controllers.InstituicaoEnsinoCursosController import (InstituicaoCursosResource,InstituicaoCursoResource,)
from controllers.municipioController import MunicipioResumoResource


api = Api(prefix='/v1')
api.add_resource(IndexResource, "/")
api.add_resource(HealthResource, "/health")
api.add_resource(InstituicoesResource, "/instituicoesensino")
api.add_resource(InstituicaoResource, "/instituicoesensino/<int:id>")
api.add_resource(InstituicoesIndicadoresResource, "/instituicoesensino/indicadores")
api.add_resource(InstituicaoCursosResource, "/instituicoesensino/<int:id>/cursos")
api.add_resource(InstituicaoCursoResource, "/instituicoesensino/<int:id>/cursos/<int:curso_id>")
api.add_resource(MunicipioResumoResource, "/municipios/<int:id>/resumo")