class Avaliacao:
    def __init__(self, id, nota, id_profissional, id_cliente):
        self.set_id(id)
        self.set_nota(nota)
        self.set_id_profissional(id_profissional)
        self.set_id_cliente(id_cliente)

    def get_id(self): return self.__id
    def get_nota(self): return self.__nota
    def get_id_profissional(self): return self.__id_profissional
    def get_id_cliente(self): return self.__id_cliente

    def set_id(self, id): self.__id = id
    def set_nota(self, nota):
        if nota < 0 or nota > 10:
            raise ValueError("A nota deve estar entre 0 e 10.")
        self.__nota = float(nota)
    def set_id_profissional(self, id_profissional): self.__id_profissional = id_profissional
    def set_id_cliente(self, id_cliente): self.__id_cliente = id_cliente