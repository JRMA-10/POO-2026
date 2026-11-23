import pyodbc

try:
    string_conexao = 'Driver={ODBC Driver 17 for SQL Server};Server=.;Database=joaorafael;UID=sa;PWD=senha@12345'

    conexao = pyodbc.connect(string_conexao)
    print("Conexão bem-sucedida!")

    cursor = conexao.cursor()
    cursor.execute('SELECT sigla, nome from Estado')
    registros = cursor.fetchall()
    for reg in registros:
        print(f'Sigla: {reg[0]}; Nome: {reg[1]}')

    print()

except Exception as err:
    print(f"Erro BD: {err}")