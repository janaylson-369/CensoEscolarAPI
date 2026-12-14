from repositories.municipioRepository import MunicipioRepository


class municipioService():
    def __init__(self):
        self.municipioRepository = MunicipioRepository()

    def get_resumo(self, id):
        return self.municipioRepository.getResumoByMunicipio(id)