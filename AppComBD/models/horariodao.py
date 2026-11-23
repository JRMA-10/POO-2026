from models.horario import Horario
import pyodbc


class HorarioDAO:
    def __init__(self):
        self.__conexao = None
        self.__cursor = None
        self.__abrir()

    def inserir(self, obj):
        sql = """
        INSERT INTO horario (data, confirmado, id_cliente, id_servico)
        VALUES (?, ?, ?, ?)
        """
        self.__cursor.execute(sql, (
            obj.get_data(),
            obj.get_confirmado(),
            obj.get_id_cliente(),
            obj.get_id_servico(),
        ))
        self.__salvar()

    def listar(self):
        sql = "SELECT id, data, confirmado, id_cliente, id_servico FROM horario"
        self.__cursor.execute(sql)
        rows = self.__cursor.fetchall()
        return [
            Horario(id, data, confirmado, id_cliente, id_servico)
            for id, data, confirmado, id_cliente, id_servico in rows
        ]

    def listar_id(self, id):
        sql = "SELECT id, data, confirmado, id_cliente, id_servico FROM horario WHERE id = ?"
        self.__cursor.execute(sql, (id,))
        row = self.__cursor.fetchone()
        return Horario(*row) if row else None

    def atualizar(self, obj):
        sql = """
        UPDATE horario
        SET data = ?, confirmado = ?, id_cliente = ?, id_servico = ?
        WHERE id = ?
        """
        self.__cursor.execute(sql, (
            obj.get_data(),
            obj.get_confirmado(),
            obj.get_id_cliente(),
            obj.get_id_servico(),
            obj.get_id(),
        ))
        self.__salvar()

    def excluir(self, id):
        sql = "DELETE FROM horario WHERE id = ?"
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