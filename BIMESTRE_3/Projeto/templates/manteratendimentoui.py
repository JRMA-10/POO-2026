import streamlit as st
import pandas as pd
import time
from service import Service
from datetime import datetime

class ManterAtendimentoUI:
    def main():
        st.subheader("Cadastro de Atendimentos")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterAtendimentoUI.listar()
        with tab2: ManterAtendimentoUI.inserir()
        with tab3: ManterAtendimentoUI.atualizar()
        with tab4: ManterAtendimentoUI.excluir()
        
    def listar():
        atendimentos = Service.atendimento_listar()
        if len(atendimentos) == 0:
            st.write("Nenhum atendimento cadastrado")
        else:
            list_dic = []
            for obj in atendimentos:
                horario = Service.horario_listar_id(obj.get_id_horario())
                data_horario = horario.get_data() if horario is not None else None
                list_dic.append({
                    "id": obj.get_id(),
                    "data": obj.get_data(),
                    "queixa_principal": obj.get_queixa_principal(),
                    "historico_saude": obj.get_historico_saude(),
                    "avaliacao": obj.get_avaliacao(),
                    "prescricao": obj.get_prescricao(),
                    "horário": data_horario,
                })
            df = pd.DataFrame(list_dic)
            st.dataframe(df)
    def inserir():
        horarios = Service.horario_listar()
        horario = st.selectbox("Informe o horário", horarios, index=None)
        queixa_principal = st.text_input("Informe a queixa principal")
        historico_saude = st.text_input("Informe o histórico de saúde")
        avaliacao = st.text_input("Informe a avaliação médica")
        prescricao = st.text_input("Informe a prescrição")

        if st.button("Inserir"):
            try:
                if horario is None:
                    raise ValueError("Selecione um horário")

                id_horario = horario.get_id()
                data_atendimento = horario.get_data()

                Service.atendimento_inserir(
                    data_atendimento,
                    queixa_principal,
                    historico_saude,
                    avaliacao,
                    prescricao,
                    id_horario,
                )
                st.success("Atendimento inserido com sucesso")
            except ValueError as e:
                st.error(e)
            finally: 
                time.sleep(2)
                st.rerun()

    def atualizar():
        atendimentos = Service.atendimento_listar()
        if len(atendimentos) == 0: st.write("Nenhum atendimento cadastrado")
        else:
            horarios = Service.horario_listar()
            op = st.selectbox("Atualização de atendimento", atendimentos, key="select_atendimento_atualizar")
            
            # Preenchendo os campos com os valores atuais do atendimento selecionado
            data = st.text_input("Informe a nova data e o horário do serviço", op.get_data().strftime("%d/%m/%Y %H:%M"), key="data_atualizar")
            queixa_principal = st.text_input("Informe a queixa principal", op.get_queixa_principal(), key="queixa_atualizar")
            historico_saude = st.text_input("Informe o histórico de saúde", op.get_historico_saude(), key="historico_atualizar")
            avaliacao = st.text_input("Informe a avaliação médica", op.get_avaliacao(), key="avaliacao_atualizar")
            prescricao = st.text_input("Informe a prescrição", op.get_prescricao(), key="prescricao_atualizar")
            
            id_horario = None if op.get_id_horario() in [0, None] else op.get_id_horario()
            
            default_idx = next((i for i, c in enumerate(horarios) if c.get_id() == id_horario), 0)
            horario = st.selectbox("Informe o novo horario", horarios, index=default_idx, key="horario_atualizar")
            
            if st.button("Atualizar Atendimento", key="btn_atualizar"):
                try: 
                    id_horario_novo = None
                    if horario != None: 
                        id_horario_novo = horario.get_id()
                    
                    Service.atendimento_atualizar(op.get_id(), datetime.strptime(data, "%d/%m/%Y %H:%M"), queixa_principal, historico_saude, avaliacao, prescricao, id_horario_novo)
                    
                    st.success("Atendimento atualizado com sucesso")
                except ValueError as e: 
                    st.error(e)
                finally: 
                    time.sleep(2)
                    st.rerun()
    def excluir():
        atendimentos = Service.atendimento_listar()
        if len(atendimentos) == 0: st.write("Nenhum atendimento cadastrado")
        else: 
            op = st.selectbox("Exclusão de Atendimentos", atendimentos)
            if st.button("Excluir"):
                try: 
                    id = op.get_id()
                    Service.atendimento_excluir(id)
                    st.success("Atendimento excluído com sucesso")
                except ValueError as e: 
                    st.error(e)
                finally: 
                    time.sleep(2)
                    st.rerun()
