from models.servico import Servico
import pyodbc


class ServicoDAO:
    def __init__(self):
        self.__conexao = None
        self.__cursor = None
        self.__abrir()

    def inserir(self, obj):
        sql = """
        INSERT INTO servico (descricao, valor)
        VALUES (?, ?)
        """
        self.__cursor.execute(sql, (
            obj.get_descricao(),
            obj.get_valor(),
        ))
        self.__salvar()

    def listar(self):
        sql = "SELECT id, descricao, valor FROM servico"
        self.__cursor.execute(sql)
        rows = self.__cursor.fetchall()
        return [Servico(id, descricao, valor) for id, descricao, valor in rows]

    def listar_id(self, id):
        sql = "SELECT id, descricao, valor FROM servico WHERE id = ?"
        self.__cursor.execute(sql, (id,))
        row = self.__cursor.fetchone()
        return Servico(*row) if row else None

    def atualizar(self, obj):
        sql = """
        UPDATE servico
        SET descricao = ?, valor = ?
        WHERE id = ?
        """
        self.__cursor.execute(sql, (
            obj.get_descricao(),
            obj.get_valor(),
            obj.get_id(),
        ))
        self.__salvar()

    def excluir(self, id):
        sql = "DELETE FROM servico WHERE id = ?"
        self.__cursor.execute(sql, (id,))
        self.__salvar()

    def __abrir(self):
        try:
            self.__string_conexao = 'Driver={ODBC Driver 17 for SQL Server};Server=.;Database=joaorafael;UID=sa;PWD=senha@12345'
            self.__conexao = pyodbc.connect(self.__string_conexao)
            self.__cursor = self.__conexao.cursor()
        except Exception as err:
            print(f"Erro BD: {err}")
            raise

    def __salvar(self):
        self.__conexao.commit()