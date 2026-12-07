
from repositories.instituicaoEnsinoRepository import InstituicaoEnsinoRepository


class instituicaoEnsinoCursosService():
    def __init__(self):
        self.instituicaoEnsinoRepository = InstituicaoEnsinoRepository()
    
    def get_cursos_by_instituicao(self, id):
        return self.instituicaoEnsinoRepository.getCursosByInstituicao(id)
    