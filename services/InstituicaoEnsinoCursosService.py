from repositories.instituicaoEnsinoRepository import InstituicaoEnsinoRepository
from repositories.cursoTecnicoRepository import CursoTecnicoRepository


class instituicaoEnsinoCursosService():
    def __init__(self):
        self.instituicaoEnsinoRepository = InstituicaoEnsinoRepository()
        self.cursoTecnicoRepository = CursoTecnicoRepository()
    
    def get_cursos_by_instituicao(self, id):
        return self.cursoTecnicoRepository.getCursosByInstituicao(id)

    def create_curso(self, id, dados):
        instituicao = self.instituicaoEnsinoRepository.getInstituicao(id)
        if instituicao is None:
            return None

        dados["co_entidade"] = instituicao.co_entidade
        return self.cursoTecnicoRepository.insertCurso(dados)

    def update_curso(self, id, curso_id, dados_validados):
        instituicao = self.instituicaoEnsinoRepository.getInstituicao(id)
        if instituicao is None:
            return None

        curso = self.cursoTecnicoRepository.getCursoById(curso_id)
        if curso is None or curso.co_entidade != instituicao.co_entidade:
            return None

        return self.cursoTecnicoRepository.updateCurso(curso_id, dados_validados)

    def delete_curso(self, id, curso_id):
        instituicao = self.instituicaoEnsinoRepository.getInstituicao(id)
        if instituicao is None:
            return False

        curso = self.cursoTecnicoRepository.getCursoById(curso_id)
        if curso is None or curso.co_entidade != instituicao.co_entidade:
            return False

        return self.cursoTecnicoRepository.deleteCurso(curso_id)