from dao_sql.dao import DAO
from models.cliente import Cliente

class ClienteDAO(DAO):
    @classmethod
    def inserir(cls, obj):
        cls.abrir()
        sql = """
            INSERT INTO cliente (nome, email, fone, senha)
            VALUES (?, ?, ?, ?)
        """
        cls.execute(sql, (obj.get_nome(), obj.get_email(), obj.get_fone(), obj.get_senha()))
        cls.fechar()

    @classmethod
    def listar(cls):
        cls.abrir()
        sql = "SELECT id, nome, email, fone, senha, imagem FROM cliente"
        cursor = cls.execute(sql)
        rows = cursor.fetchall()
        objs = [Cliente(id, nome, email, fone, senha, imagem) for (id, nome, email, fone, senha, imagem) in rows]
        cls.fechar()
        return objs

    @classmethod
    def listar_id(cls, id):
        cls.abrir()
        sql = "SELECT id, nome, email, fone, senha, imagem FROM cliente WHERE id = ?"
        cursor = cls.execute(sql, (id,))
        row = cursor.fetchone()
        obj = Cliente(*row) if row else None
        cls.fechar()
        return obj

    @classmethod
    def atualizar(cls, obj):
        cls.abrir()
        sql = """
            UPDATE cliente SET nome=?, email=?, fone=?, senha=?, imagem=?
            WHERE id=?
        """
        cls.execute(sql, (obj.get_nome(), obj.get_email(), obj.get_fone(), obj.get_senha(), obj.get_imagem(), obj.get_id()))
        cls.fechar()

    @classmethod
    def excluir(cls, obj):
        cls.abrir()
        sql = "DELETE FROM cliente WHERE id=?"
        cls.execute(sql, (obj,))
        cls.fechar()