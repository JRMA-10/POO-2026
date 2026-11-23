from models.cliente import Cliente
import pyodbc


class ClienteDAO:
    def __init__(self):
        self.__conexao = None
        self.__cursor = None
        self.__abrir()

    def inserir(self, obj):
        sql = """
        INSERT INTO cliente (nome, email, fone)
        VALUES (?, ?, ?)
        """
        self.__cursor.execute(sql, (
            obj.get_nome(),
            obj.get_email(),
            obj.get_fone(),
        ))
        self.__salvar()

    def listar(self):
        sql = "SELECT id, nome, email, fone FROM cliente"
        self.__cursor.execute(sql)
        rows = self.__cursor.fetchall()
        return [Cliente(id, nome, email, fone) for id, nome, email, fone in rows]

    def listar_id(self, id):
        sql = "SELECT id, nome, email, fone FROM cliente WHERE id = ?"
        self.__cursor.execute(sql, (id,))
        row = self.__cursor.fetchone()
        return Cliente(*row) if row else None

    def atualizar(self, obj):
        sql = """
        UPDATE cliente
        SET nome = ?, email = ?, fone = ?
        WHERE id = ?
        """
        self.__cursor.execute(sql, (
            obj.get_nome(),
            obj.get_email(),
            obj.get_fone(),
            obj.get_id(),
        ))
        self.__salvar()

    def excluir(self, id):
        sql = "DELETE FROM cliente WHERE id = ?"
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