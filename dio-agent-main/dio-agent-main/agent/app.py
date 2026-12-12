import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()
    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

    cursor.execute(
        "SELECT password FROM usuarios WHERE username = ?",
        (usuario,),
    )
    linha = cursor.fetchone()
    ...
    if linha is None:
        verificar_senha(senha, _HASH_FICTICIO)  # mesmo custo de usuário real
        return False
    return verificar_senha(senha, linha[0])

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."
    

    