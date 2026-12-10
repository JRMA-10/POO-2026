from models.cliente import Cliente
from dao_sql.clientedao import ClienteDAO
from models.servico import Servico
from dao_sql.servicodao import ServicoDAO
from models.horario import Horario
from dao_sql.horariodao import HorarioDAO
from models.atendimento import Atendimento
from dao_sql.atendimentodao import AtendimentoDAO
from models.profissional import Profissional
from dao_sql.profissionaldao import ProfissionalDAO
from models.atendimentoitens import AtendimentoItens
from dao_sql.atendimentoitensdao import AtendimentoItensDAO
from models.avaliacao import Avaliacao
from dao_sql.avaliacaodao import AvaliacaoDAO
from datetime import datetime, timedelta

class Service:
    @staticmethod
    def cliente_inserir(nome, email, fone, senha):
        clientes = ClienteDAO().listar()
        for c in clientes: 
            if c.get_email().strip() == email.strip(): raise ValueError('Email igual a existente')
        obj = Cliente(0, nome, email, fone, senha)
        ClienteDAO().inserir(obj)
    @staticmethod
    def cliente_listar():
        r = ClienteDAO().listar()
        r.sort(key = lambda obj : obj.get_nome().casefold())
        return r
    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)
    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha, imagem=''):
        nome_limpo = nome.strip()
        email_limpo = email.strip()
        clientes = ClienteDAO().listar()
        cliente_atual = None
        for c in clientes:
            if c.get_id() == id:
                cliente_atual = c
            elif c.get_email().strip() == email_limpo:
                raise ValueError('Email igual a existente')
        eh_proprio_admin = (
            cliente_atual is not None
            and cliente_atual.get_nome().strip().lower() == 'admin'
        )
        if not eh_proprio_admin and (nome_limpo.lower() == 'admin' or email_limpo.lower() == 'admin'):
            raise ValueError("Você não pode trocar seu nome para admin!")
        if cliente_atual is not None:
            if (
                cliente_atual.get_email().strip() == email_limpo
                and cliente_atual.get_nome() == nome
                and cliente_atual.get_fone() == fone
                and cliente_atual.get_senha() == senha
                and cliente_atual.get_imagem() == imagem
            ):
                raise ValueError("Os dados não foram alterados")
        obj = Cliente(id, nome, email, fone, senha, imagem)
        ClienteDAO().atualizar(obj)

    @staticmethod
    def cliente_excluir(id):
        atendimentos = AtendimentoDAO().listar()
        for a in atendimentos:
            id_horario = a.get_id_horario()
            horario = HorarioDAO().listar_id(id_horario)
            if horario != None and horario.get_id_cliente() == id and horario.get_confirmado():
                raise ValueError("Cliente cadastrado em serviços!")
        ClienteDAO().excluir(id)

    @staticmethod
    def cliente_criar_admin():
        for c in Service.cliente_listar():
            if c.get_email() == "admin": return
        Service.cliente_inserir("admin", "admin", "fone", "1234") # Aqui se cria o adm
    @staticmethod
    def cliente_autenticar(email, senha):
        for c in Service.cliente_listar():
            if c.get_email() == email and c.get_senha() == senha:
                return {"id": c.get_id(), "nome": c.get_nome()} # retorna id e nome
        return None
    @staticmethod
    def get_id_admin(): 
        for i in Service.cliente_listar(): 
            if i.get_email() == 'admin': 
                return i.get_id()

    @staticmethod
    def servico_inserir(descricao, valor):
        obj = Servico(0, descricao, valor)
        ServicoDAO().inserir(obj)
    @staticmethod
    def servico_listar():
        return ServicoDAO().listar()
    @staticmethod
    def servico_listar_id(id):
        return ServicoDAO().listar_id(id)
    @staticmethod
    def servico_atualizar(id, descricao, valor):
        obj = Servico(id, descricao, valor)
        ServicoDAO().atualizar(obj)
    @staticmethod
    def servico_excluir(id):
        ServicoDAO().excluir(id)


    @staticmethod
    def horario_inserir(data, confirmado, id_cliente, id_servico, id_profissional):
        horarios = HorarioDAO().listar()
        for h in horarios: 
            profissional = h.get_id_profissional()
            if h.get_data() == data and profissional == id_profissional: raise ValueError()
        c = Horario(0, data)
        c.set_confirmado(confirmado)
        c.set_id_cliente(id_cliente)
        c.set_id_servico(id_servico)
        c.set_id_profissional(id_profissional)
        HorarioDAO().inserir(c)
    @staticmethod
    def horario_listar():
        r = HorarioDAO().listar()
        r.sort(key = lambda obj : obj.get_data())
        return r
    @staticmethod
    def horario_listar_id(id): return HorarioDAO().listar_id(id)

    @staticmethod
    def horario_atualizar(id, data, confirmado, id_cliente, id_servico, id_profissional):
        horarios = HorarioDAO().listar()
        for h in horarios: 
            profissional = h.get_id_profissional()
            #if h.get_data() == data and profissional == id_profissional: raise ValueError
        c = Horario(id, data)
        c.set_confirmado(confirmado)
        c.set_id_cliente(id_cliente)
        c.set_id_servico(id_servico)
        c.set_id_profissional(id_profissional)
        HorarioDAO().atualizar(c)

    @staticmethod
    def horario_excluir(id):
        horario = HorarioDAO().listar_id(id)
        if horario is None:
            raise ValueError("Horário não encontrado")

        atendimentos = AtendimentoDAO().listar()
        for a in atendimentos:
            if a.get_id_horario() == horario.get_id() and a.get_id_cliente() is not None:
                raise ValueError("Não é possível excluir um horário com atendimento agendado")

        HorarioDAO().excluir(id)

    @staticmethod
    def horario_listar_disponiveis(id_profissional): 
        r = []
        agora = datetime.now()
        for h in Service.horario_listar(): 
            if h.get_data() >= agora and h.get_id_profissional() == id_profissional and not h.get_confirmado(): 
                r.append(h)
        r.sort(key = lambda h : h.get_data())
        return r
    @staticmethod
    def horario_listar_confirmacao(id_profissional): 
        r = []
        agora = datetime.now()
        for h in Service.horario_listar(): 
            if h.get_data() >= agora and h.get_id_profissional() == id_profissional and h.get_id_cliente() != None and h.get_confirmado() != True: 
                r.append(h)
        r.sort(key = lambda h : h.get_data())
        return r
    @staticmethod
    def cliente_visualizar_agenda(id_cliente):
        r = []
        for h in Service.horario_listar(): 
            if h.get_id_cliente() == id_cliente: 
                r.append(h)
        return r
    @staticmethod
    def horarios_atendimento(id_profissional): 
        r = []
        for h in Service.horario_listar(): 
            if h.get_id_profissional() == id_profissional and h.get_confirmado(): 
                r.append(h)
        r.sort(key = lambda h : h.get_data())
        return r
    
    @staticmethod
    def horario_abrir_minha_agenda(data, horario_inicio, horario_fim, intervalo, id_profissional): 
        data_inicio = datetime.strptime(data + " " + horario_inicio, "%d/%m/%Y %H:%M")
        data_fim = datetime.strptime(data + " " + horario_fim, "%d/%m/%Y %H:%M")
        delta = timedelta(minutes = intervalo) 
        x = data_inicio
        while x <= data_fim:
            Service.horario_inserir(x, False, None, None, id_profissional)
            x += delta
    @staticmethod
    def horarios_listar_confirmados_hoje(): 
        horarios = Service.horario_listar()
        horarios_hoje = []
        for h in horarios:
            data = h.get_data().strftime("%d/%m/%Y %M:%H")
            data = data[:10]
            data = datetime.strptime(data, "%d/%m/%Y")
            data_agora = datetime.now().strftime("%d/%m/%Y")
            data_agora = datetime.strptime(data_agora, "%d/%m/%Y")
            if h.get_confirmado() and data == data_agora: 
                horarios_hoje.append(h)
        if len(horarios_hoje) == 0: return None
        horarios_hoje.sort(key = lambda h : h.get_data())
        return horarios_hoje
    @staticmethod
    def agenda_profissionais(id_profissional): 
        horarios = Service.horario_listar()
        agendamentos = []
        for h in horarios: 
            if h.get_id_profissional() == id_profissional: agendamentos.append(h)
        if len(agendamentos) == 0: return None
        agendamentos.sort(key = lambda h : h.get_data())
        return agendamentos

    @staticmethod
    def atendimento_inserir(data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, total=0.0, pago=False):
        obj = Atendimento(0, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, total, pago)
        AtendimentoDAO().inserir(obj)

    @staticmethod
    def atendimento_listar(): return AtendimentoDAO().listar()

    @staticmethod
    def atendimento_listar_id(id):
        return AtendimentoDAO().listar_id(id)

    @staticmethod
    def atendimento_atualizar(id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario):
        # Mantém o total e o status pago que já estavam salvos no banco
        atual = Service.atendimento_listar_id(id)
        total = atual.get_total() if atual else 0.0
        pago = atual.get_pago() if atual else False
        obj = Atendimento(id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, total, pago)
        AtendimentoDAO().atualizar(obj)

    @staticmethod
    def atendimento_excluir(id):
        obj = Service.atendimento_listar_id(id)
        if obj:
            AtendimentoDAO().excluir(obj)

    @staticmethod
    def atendimento_itens_listar_por_atendimento(id_atendimento):
        return [
            i for i in Service.atendimento_itens_listar()
            if i.get_id_atendimento() == id_atendimento
        ]

    @staticmethod
    def atendimento_calcular_total(id_atendimento):
        itens = Service.atendimento_itens_listar_por_atendimento(id_atendimento)
        return sum(item.get_valor() for item in itens)

    @staticmethod
    def _atualizar_total_atendimento(id_atendimento):
        atendimento = Service.atendimento_listar_id(id_atendimento)
        if atendimento:
            total = Service.atendimento_calcular_total(id_atendimento)
            atendimento.set_total(total)
            AtendimentoDAO().atualizar(atendimento)

    @staticmethod
    def pagar_atendimento(a):
        a.set_pago(True)
        AtendimentoDAO().atualizar(a)

    @staticmethod
    def atendimento_itens_inserir(id_atendimento, id_servico, qnt, valor):
        obj = AtendimentoItens(0, id_atendimento, id_servico, qnt, valor)
        # 1º: insere o item no banco
        AtendimentoItensDAO().inserir(obj)
        # 2º: depois recalcula o total já incluindo o item novo
        Service._atualizar_total_atendimento(id_atendimento)

    @staticmethod
    def atendimento_itens_listar():
        return AtendimentoItensDAO().listar()

    @staticmethod
    def atendimento_itens_listar_id(id):
        return AtendimentoItensDAO().listar_id(id)

    @staticmethod
    def atendimento_itens_atualizar(id, id_atendimento, id_servico, qnt, valor):
        obj = AtendimentoItens(id, id_atendimento, id_servico, qnt, valor)
        AtendimentoItensDAO().atualizar(obj)
        Service._atualizar_total_atendimento(id_atendimento)

    @staticmethod
    def atendimento_itens_excluir(id):
        obj = Service.atendimento_itens_listar_id(id)
        if obj:
            id_atendimento = obj.get_id_atendimento()
            AtendimentoItensDAO().excluir(obj)
            Service._atualizar_total_atendimento(id_atendimento)
     
    @staticmethod
    def profissional_inserir(nome, email, especialidade, senha, imagem=''):
        profissionais = ProfissionalDAO().listar()
        for p in profissionais: 
            if p.get_email().strip() == email.strip(): raise ValueError
        obj = Profissional(0, nome, email, especialidade, senha, imagem)
        ProfissionalDAO().inserir(obj)

    @staticmethod
    def profissional_listar():
        r = ProfissionalDAO().listar()
        r.sort(key = lambda obj : obj.get_nome().casefold())
        return r
    @staticmethod
    def profissional_listar_id(id):
        return ProfissionalDAO().listar_id(id)
    @staticmethod
    def profissional_atualizar(id, nome, email, especialidade, senha, imagem = ""):
        profissionais = ProfissionalDAO().listar()
        for p in profissionais: 
            #if p.get_email().strip() == email.strip() or email.strip() == 'admin': raise ValueError
            if email.strip() == 'admin': raise ValueError
        obj = Profissional(id, nome, email, especialidade, senha, imagem)
        ProfissionalDAO().atualizar(obj)

    @staticmethod
    def profissional_excluir(id):
        atendimentos = AtendimentoDAO().listar()
        for a in atendimentos: 
            id_horario = a.get_id_horario()
            horario = HorarioDAO().listar_id(id_horario)
            if horario.get_id_profissional() == id and horario.get_confirmado(): raise ValueError
            ProfissionalDAO().excluir(id)

    @staticmethod
    def profissional_autenticar(email, senha): # Aqui ocorre a autenticação
        for c in Service.profissional_listar():
            if c.get_email() == email and c.get_senha() == senha:
                return {"id": c.get_id(), "nome": c.get_nome()}
        return None

    @staticmethod
    def total_meus_atendimentos(id_profissional, dt_inicial, dt_final):
        servicos = ServicoDAO().listar()
        servicos.sort(key = lambda obj: obj.get_descricao().casefold())
        dic = {s.get_id(): 0 for s in servicos}
        for h in HorarioDAO().listar():
            if h.get_confirmado() and h.get_id_profissional() == id_profissional and h.get_id_servico() in dic and dt_inicial <= h.get_data().date() <= dt_final:
                dic[h.get_id_servico()] += 1
        return dic
    
    @staticmethod
    def total_atendimentos_profissionais(dt_inicial, dt_final):
        horarios = Service.horario_listar()
        profissionais = Service.profissional_listar()
        resultado = {}

        for p in profissionais:
            total = 0
            for h in horarios:
                if (
                    h.get_id_profissional() == p.get_id()
                    and h.get_id_servico() not in (None, 0)
                    and dt_inicial <= h.get_data().date() <= dt_final
                ):
                    total += 1
            resultado[p.get_nome()] = total

        return resultado

    @staticmethod
    def agenda_semana():
        hoje = datetime.now().date()
        limite = hoje + timedelta(days=7)
        horarios = Service.horario_listar()  # já vem ordenado da menor para a maior data

        agenda = []
        for h in horarios:
            data_horario = h.get_data().date()
            # Verifica se está entre hoje e os próximos 7 dias e se está agendado
            if hoje <= data_horario <= limite and h.get_id_cliente() not in (None, 0):
                cliente = Service.cliente_listar_id(h.get_id_cliente())
                servico = Service.servico_listar_id(h.get_id_servico())
                profissional = Service.profissional_listar_id(h.get_id_profissional())

                agenda.append({
                    "id": h.get_id(),
                    "data": h.get_data().strftime("%d/%m/%Y %H:%M"),
                    "cliente": cliente.get_nome() if cliente else "",
                    "servico": servico.get_descricao() if servico else "",
                    "profissional": profissional.get_nome() if profissional else ""
                })
        return agenda

    @staticmethod
    def avaliacao_inserir(nota, id_profissional, id_cliente):
        horarios_cliente = Service.cliente_visualizar_agenda(id_cliente)
        teve_atendimento = any(
            h.get_id_profissional() == id_profissional and h.get_confirmado()
            for h in horarios_cliente
        )
        if not teve_atendimento:
            raise ValueError("Você só pode avaliar profissionais com quem já teve atendimento.")

        for a in AvaliacaoDAO().listar():
            if a.get_id_profissional() == id_profissional and a.get_id_cliente() == id_cliente:
                raise ValueError("Você já avaliou este profissional.")

        obj = Avaliacao(0, nota, id_profissional, id_cliente)
        AvaliacaoDAO().inserir(obj)

    @staticmethod
    def avaliacao_listar():
        return AvaliacaoDAO().listar()

    @staticmethod
    def avaliacao_listar_id(id):
        return AvaliacaoDAO().listar_id(id)

    @staticmethod
    def avaliacao_atualizar(id, nota, id_profissional, id_cliente):
        obj = Avaliacao(id, nota, id_profissional, id_cliente)
        AvaliacaoDAO().atualizar(obj)

    @staticmethod
    def avaliacao_excluir(id):
        AvaliacaoDAO().excluir(id)

    @staticmethod
    def profissionais_para_avaliar(id_cliente):
        horarios_cliente = Service.cliente_visualizar_agenda(id_cliente)
        ids_atendidos = {
            h.get_id_profissional()
            for h in horarios_cliente
            if h.get_confirmado()
        }
        ids_ja_avaliados = {
            a.get_id_profissional()
            for a in AvaliacaoDAO().listar()
            if a.get_id_cliente() == id_cliente
        }
        ids_disponiveis = ids_atendidos - ids_ja_avaliados
        return [p for p in Service.profissional_listar() if p.get_id() in ids_disponiveis]

    @staticmethod
    def profissional_media_nota(id_profissional):
        avaliacoes = AvaliacaoDAO().listar()
        notas = [a.get_nota() for a in avaliacoes if a.get_id_profissional() == id_profissional]
        if len(notas) == 0:
            return None
        return round(sum(notas) / len(notas), 1)