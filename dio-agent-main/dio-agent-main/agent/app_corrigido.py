"""Login seguro: consulta parametrizada e senha armazenada com hash.

Requisitos: Python 3.9+ (usa apenas a biblioteca padrão).
"""

import hashlib
import hmac
import os
import sqlite3
from contextlib import closing

BANCO = "banco_de_dados.db"
ALGORITMO = "sha256"
ITERACOES_PBKDF2 = 600_000
MIN_ITERACOES = 100_000
MAX_ITERACOES = 2_000_000
TAMANHO_MAX_USUARIO = 150
TAMANHO_MAX_SENHA = 1024


def hash_senha(senha: str, salt: bytes | None = None) -> str:
    """Gera um hash PBKDF2-HMAC-SHA256 com salt aleatório de 16 bytes."""
    if salt is None:
        salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        ALGORITMO, senha.encode("utf-8"), salt, ITERACOES_PBKDF2
    )
    return f"pbkdf2_{ALGORITMO}${ITERACOES_PBKDF2}${salt.hex()}${digest.hex()}"


def verificar_senha(senha: str, armazenada: str) -> bool:
    """Compara a senha recebida com o hash armazenado em tempo constante."""
    try:
        algoritmo, iteracoes, salt_hex, digest_hex = armazenada.split("$")
        if algoritmo != f"pbkdf2_{ALGORITMO}":
            return False

        iteracoes = int(iteracoes)
        # Hash fora de faixa plausível (ex.: DB adulterado com iterações altas)
        # não pode ser usado para desacelerar o processo (negligência de recursos).
        if not MIN_ITERACOES <= iteracoes <= MAX_ITERACOES:
            return False

        salt = bytes.fromhex(salt_hex)
        esperado = bytes.fromhex(digest_hex)
        calculado = hashlib.pbkdf2_hmac(
            ALGORITMO, senha.encode("utf-8"), salt, iteracoes
        )
        return hmac.compare_digest(calculado, esperado)
    except (AttributeError, TypeError, ValueError):
        return False


# Hash fictício com o mesmo custo de um hash real: quando o usuário não existe,
# o mesmo trabalho é feito para que o tempo de resposta não revele quais
# usernames são válidos (enumeração por tempo).
_HASH_FICTICIO = hash_senha("valor-aleatorio-nao-usado")


def fazer_login(usuario: str, senha: str) -> bool:
    """Autentica o usuário. Retorna True apenas para credenciais válidas."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return False
    if not usuario or len(usuario) > TAMANHO_MAX_USUARIO or len(senha) > TAMANHO_MAX_SENHA:
        return False

    try:
        with closing(sqlite3.connect(BANCO)) as conexao:
            cursor = conexao.cursor()
            # A query nunca interpola valores: os parâmetros vão como dados,
            # não como parte do código SQL.
            cursor.execute(
                "SELECT password FROM usuarios WHERE username = ?",
                (usuario,),
            )
            linha = cursor.fetchone()
    except sqlite3.Error:
        # Falha interna não deve vazar detalhes para o chamador.
        return False

    if linha is None:
        # Mesmo custo computacional de um usuário existente.
        verificar_senha(senha, _HASH_FICTICIO)
        return False

    return verificar_senha(senha, linha[0])


def criar_usuario(usuario: str, senha: str) -> None:
    """Cria um usuário já com a senha hasheada (uso na cadastro/registro)."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        raise ValueError("Usuário e senha devem ser textos.")
    if not usuario or len(usuario) > TAMANHO_MAX_USUARIO:
        raise ValueError("Usuário inválido.")
    if not senha or len(senha) > TAMANHO_MAX_SENHA:
        raise ValueError("Senha inválida.")

    try:
        with closing(sqlite3.connect(BANCO)) as conexao:
            with conexao:
                conexao.execute(
                    "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                    (usuario, hash_senha(senha)),
                )
    except sqlite3.IntegrityError as exc:
        raise ValueError("Usuário já existe.") from exc