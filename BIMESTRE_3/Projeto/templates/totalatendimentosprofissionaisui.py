import streamlit as st
import pandas as pd
from service import Service

class TotalAtendimentoProfissionaisUI:
    @staticmethod
    def main():
        st.header("Totalizar Atendimentos dos Profissionais")
        dt_inicial = st.date_input("Data inicial")
        dt_final = st.date_input("Data final")
        if dt_inicial <= dt_final:
            dic_profissionais = Service.total_atendimentos_profissionais(dt_inicial, dt_final)
            if len(dic_profissionais) == 0:
                st.write("Nenhum profissional cadastrado")
            else:
                dados = []
                for nome, qtd in dic_profissionais.items():
                    dados.append({
                        "Profissional": nome,
                        "Qtd de Serviços": qtd
                    })
                df = pd.DataFrame(dados)
                st.dataframe(df, hide_index=True)
                st.bar_chart(df, x="Profissional", y="Qtd de Serviços")
        else:
            st.error("A data inicial deve ser anterior ou igual à data final.")