import math
from models.paginacao import PAGE_DEFAULT, PER_PAGE_DEFAULT
from repositories.instituicaoEnsinoRepository import InstituicaoEnsinoRepository

class instEnsinoService():
    def __init__(self):
        self.instituicaoEnsinoRepository = InstituicaoEnsinoRepository()
    
    def get_all(self, page=PAGE_DEFAULT, per_page=PER_PAGE_DEFAULT):
        offset = (page - 1) * per_page
        itens = self.instituicaoEnsinoRepository.getAllInstituicoes(per_page, offset)
        total = self.instituicaoEnsinoRepository.countInstituicoes()
        return {
            "data": itens,
            "pagination": {
                "page": page,
                "per_page": per_page,
                "total": total,
                "total_pages": math.ceil(total / per_page) if total else 0
            }
        }

    def get_by_id(self,id):
        return self.instituicaoEnsinoRepository.getInstituicao(id)

    def create_instituicao(self, dados):
        return self.instituicaoEnsinoRepository.insertInstituicao(dados)
    
    
    def update_instituicao(self, id, dados):
        return self.instituicaoEnsinoRepository.atualizarInstituicao(id, dados)

    def get_indicadores_by_uf(self, co_uf):
        return self.instituicaoEnsinoRepository.getIndicadoresByUf(co_uf)
    
    def delete_instituicao(self, id):
        return self.instituicaoEnsinoRepository.deleteInstituicao(id)