import streamlit as st
import time
from datetime import datetime
from service import Service

class RegistrarAtendimentoUI:
    @staticmethod
    def main():
        st.header("Atendimentos")
        tab1, tab2 = st.tabs(["Inserir", "Valores"])
        with tab1:
            RegistrarAtendimentoUI.inserir()
        with tab2:
            RegistrarAtendimentoUI.valores()

    @staticmethod
    def inserir():
        data = st.text_input("Informe a Data", datetime.strftime(datetime.now(), "%d/%m/%Y"))
        queixa_principal = st.text_input("Informe a queixa principal")
        historico_saude = st.text_input("Informe o histórico de saúde")
        avaliacao = st.text_input("Informe a avaliação")
        prescricao = st.text_input("Informe a prescrição")

        horarios = Service.horarios_atendimento(st.session_state["usuario_id"])
        horario = st.selectbox("Selecione o horário", horarios)
        pago = st.checkbox("Pago")

        if st.button("Inserir"):
            if horario is None:
                st.warning("Nenhum horário disponível para registrar atendimento.")
                return
            try:
                data_dt = datetime.strptime(data, "%d/%m/%Y")
                Service.atendimento_inserir(
                    data_dt,
                    queixa_principal,
                    historico_saude,
                    avaliacao,
                    prescricao,
                    horario.get_id(),
                    0.0,
                    pago
                )
                st.success("Atendimento registrado com sucesso!")
                time.sleep(2)
                st.rerun()
            except ValueError as e:
                st.error(f"Erro ao inserir: {e}")

    @staticmethod
    def valores():
        atendimentos = Service.atendimento_listar()
        servicos = Service.servico_listar()

        atendimento = st.selectbox("Selecione um atendimento", atendimentos)
        servico = st.selectbox("Selecione um serviço", servicos)
        qnt = st.number_input("Informe a quantidade", min_value=1, step=1)

        valor = float(servico.get_valor() * qnt) if servico is not None else 0.0
        st.number_input("Valor total do item", value=valor, disabled=True)

        if st.button("Enviar"):
            if atendimento is None or servico is None:
                st.warning("Selecione um atendimento e um serviço válidos.")
                return
            try:
                Service.atendimento_itens_inserir(
                    atendimento.get_id(),
                    servico.get_id(),
                    int(qnt),
                    valor
                )
                st.success("Registro realizado com sucesso!")
                time.sleep(2)
                st.rerun()
            except Exception as e:
                st.error(f"Não foi possível fazer as alterações: {e}")