from dao_sql.dao import DAO
from models.avaliacao import Avaliacao

class AvaliacaoDAO(DAO):
    @classmethod
    def inserir(cls, obj):
        cls.abrir()
        sql = """
            INSERT INTO avaliacao (nota, id_profissional, id_cliente, id_horario)
            VALUES (?, ?, ?, ?)
        """
        cls.execute(sql, (obj.get_nota(), obj.get_id_profissional(), obj.get_id_cliente(), obj.get_id_horario()))
        cls.fechar()

    @classmethod
    def listar(cls):
        cls.abrir()
        sql = "SELECT id, nota, id_profissional, id_cliente FROM avaliacao"
        cursor = cls.execute(sql)
        rows = cursor.fetchall()
        objs = [Avaliacao(*row) for row in rows]
        cls.fechar()
        return objs

    @classmethod
    def listar_id(cls, id):
        cls.abrir()
        sql = "SELECT id, nota, id_profissional, id_cliente, id_horario FROM avaliacao WHERE id = ?"
        cursor = cls.execute(sql, (id,))
        row = cursor.fetchone()
        obj = Avaliacao(*row) if row else None
        cls.fechar()
        return obj

    @classmethod
    def atualizar(cls, obj):
        cls.abrir()
        sql = """
            UPDATE avaliacao SET nota=?, id_profissional=?, id_cliente=?, id_horario=?
            WHERE id=?
        """
        cls.execute(sql, (obj.get_nota(), obj.get_id_profissional(), obj.get_id_cliente(), obj.get_id_horario(), obj.get_id()))
        cls.fechar()

    @classmethod
    def excluir(cls, id):
        cls.abrir()
        sql = "DELETE FROM avaliacao WHERE id=?"
        cls.execute(sql, (id,))
        cls.fechar()