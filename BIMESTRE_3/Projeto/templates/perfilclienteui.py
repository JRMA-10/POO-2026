import streamlit as st
from service import Service
import time
import base64

class PerfilClienteUI:
    def main():

        st.header("Meus Dados")
        id_cliente = st.session_state['usuario_id']
        imagem_em_texto = Service.cliente_listar_id(id_cliente).get_imagem()
        if imagem_em_texto:
            try:
                bytes_recuperados = base64.b64decode(imagem_em_texto)
                st.image(bytes_recuperados, width=150)
            except Exception:
                st.warning("Nenhuma imagem válida encontrada. Faça o upload abaixo.")
                imagem_em_texto = ""
        op = Service.cliente_listar_id(st.session_state["usuario_id"])
        nome = st.text_input("Informe o novo nome", op.get_nome())
        email = st.text_input("Informe o novo e-mail", op.get_email())
        fone = st.text_input("Informe o novo fone", op.get_fone())
        senha = st.text_input("Informe a nova senha", op.get_senha(),type="password")
        foto = st.file_uploader("Insira uma imagem", type=["png", "jpg", "jpeg"])
        if st.button("Atualizar"):
            id = op.get_id()
            try: 
                if foto is not None:
                    bytes_imagem = foto.getvalue()
                    imagem_em_texto = base64.b64encode(bytes_imagem).decode("utf-8")
                Service.cliente_atualizar(id, nome, email, fone, senha, imagem_em_texto)
                st.write(Service.cliente_listar_id(st.session_state["usuario_id"]))
                st.success("Cliente atualizado com sucesso")
            except ValueError: 
                st.error("Deu erro. Faz o L")
            finally:
                time.sleep(2)
                st.rerun()