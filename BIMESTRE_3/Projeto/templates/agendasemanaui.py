import streamlit as st
import pandas as pd
from service import Service

class AgendaSemanaUI:
    @staticmethod
    def main():
        st.header("Agenda da Semana")
        agenda = Service.agenda_semana()
        if len(agenda) == 0:
            st.write("Nenhum horário agendado para os próximos 7 dias.")
        else:
            dados = []
            for item in agenda:
                dados.append({
                    "ID": item["id"],
                    "Data e Hora": item["data"],
                    "Cliente": item["cliente"],
                    "Serviço": item["servico"],
                    "Profissional": item["profissional"]
                })
            df = pd.DataFrame(dados)
            st.dataframe(df, hide_index=True)