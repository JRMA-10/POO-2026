import streamlit as st
import pandas as pd
from service import Service

class TotalMeusAtendimentosUI:
    def main():
        st.header("Totalizar Meus Atendimentos")
        dt_inicial = st.date_input("Data inicial")
        dt_final = st.date_input("Data final")
        if dt_inicial <= dt_final:
            totais = Service.total_meus_atendimentos(st.session_state["usuario_id"], dt_inicial, dt_final)
            servicos = Service.servico_listar()
            if len(servicos) == 0:
                st.write("Nenhum serviço cadastrado")
            else:
                dados = []
                for s in servicos:
                    dados.append({
                        "Serviço": s.get_descricao(),
                        "Quantidade": totais.get(s.get_id(), 0)
                    })
                df = pd.DataFrame(dados)
                st.dataframe(df, hide_index=True)
                st.bar_chart(df, x="Serviço", y="Quantidade")
        else:
            st.error("A data inicial deve ser anterior ou igual à data final.")