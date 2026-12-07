import streamlit as st
import pandas as pd
import time
from service import Service

class AvaliarProfissionalUI:
    @staticmethod
    def main():
        st.header("Avaliar Profissionais")
        tab1, tab2 = st.tabs(["Avaliar Profissional", "Média dos Profissionais"])
        with tab1:
            AvaliarProfissionalUI.avaliar()
        with tab2:
            AvaliarProfissionalUI.listar_medias()

    @staticmethod
    def avaliar():
        id_cliente = st.session_state["usuario_id"]
        profissionais = Service.profissionais_para_avaliar(id_cliente)

        if len(profissionais) == 0:
            st.info("Nenhum profissional disponível para avaliação no momento (é necessário ter tido ao menos um atendimento).")
            return

        opcoes = {f"{p.get_nome()} ({p.get_especialidade()})": p for p in profissionais}
        escolha = st.selectbox("Selecione o profissional", list(opcoes.keys()))
        profissional_selecionado = opcoes[escolha]

        nota = st.slider("Nota (0 a 10)", min_value=0.0, max_value=10.0, value=10.0, step=0.5)

        if st.button("Enviar Avaliação"):
            try:
                Service.avaliacao_inserir(nota, profissional_selecionado.get_id(), id_cliente)
                st.success("Avaliação registrada com sucesso!")
                time.sleep(1.5)
                st.rerun()
            except ValueError as erro:
                st.error(str(erro))

    @staticmethod
    def listar_medias():
        profissionais = Service.profissional_listar()
        avaliacoes = Service.avaliacao_listar()

        if len(profissionais) == 0:
            st.write("Nenhum profissional cadastrado.")
            return

        dados = []
        for p in profissionais:
            media = Service.profissional_media_nota(p.get_id())
            qtd = sum(1 for a in avaliacoes if a.get_id_profissional() == p.get_id())
            dados.append({
                "Profissional": p.get_nome(),
                "Especialidade": p.get_especialidade(),
                "Média": f"{media:.1f} / 10" if media is not None else "Sem avaliações",
                "Total de Avaliações": qtd
            })

        df = pd.DataFrame(dados)
        st.dataframe(df, hide_index=True)