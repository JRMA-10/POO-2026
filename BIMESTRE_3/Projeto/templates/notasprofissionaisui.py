import streamlit as st
import pandas as pd
from service import Service

class NotasProfissionaisUI:
    @staticmethod
    def main():
        st.header("Notas dos Profissionais")
        profissionais = Service.profissional_listar()
        avaliacoes = Service.avaliacao_listar()

        if len(profissionais) == 0:
            st.write("Nenhum profissional cadastrado.")
            return

        dados_tabela = []
        dados_grafico = []

        for p in profissionais:
            media = Service.profissional_media_nota(p.get_id())
            qtd = sum(1 for a in avaliacoes if a.get_id_profissional() == p.get_id())

            dados_tabela.append({
                "Profissional": p.get_nome(),
                "Especialidade": p.get_especialidade(),
                "Média": f"{media:.1f} / 10" if media is not None else "Sem avaliações",
                "Total de Avaliações": qtd
            })

            # Mantém valor numérico (0.0 se não houver nota) para o gráfico renderizar corretamente
            dados_grafico.append({
                "Profissional": p.get_nome(),
                "Média": media if media is not None else 0.0
            })

        df_tabela = pd.DataFrame(dados_tabela)
        st.dataframe(df_tabela, hide_index=True)

        df_grafico = pd.DataFrame(dados_grafico)
        st.bar_chart(df_grafico, x="Profissional", y="Média")