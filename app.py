"""Exercício local. A função antiga só existe para comparação com dados fictícios."""
import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing


def derivar(senha, sal):
    return hashlib.scrypt(senha.encode(), salt=sal, n=2**14, r=8, p=1)


def laboratorio():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE usuarios (nome TEXT PRIMARY KEY, sal BLOB, verificador BLOB)")
    for nome in ("Ana", "D'Oeste"):
        sal = secrets.token_bytes(16)
        db.execute("INSERT INTO usuarios VALUES (?, ?, ?)",
                   (nome, sal, derivar("aula-ficticia", sal)))
    return db


def conferir(registro, senha):
    if registro is None:
        return False
    sal, esperado = registro
    return hmac.compare_digest(derivar(senha, sal), esperado)


def login_antes(db, nome, senha):
    """Somente para o teste de regressão. Não reutilizar."""
    sql = "SELECT sal, verificador FROM usuarios WHERE nome = '" + nome + "'"
    return conferir(db.execute(sql).fetchone(), senha)


def login(db, nome, senha):
    registro = db.execute(
        "SELECT sal, verificador FROM usuarios WHERE nome = ?", (nome,)
    ).fetchone()
    return conferir(registro, senha)


if __name__ == "__main__":
    with closing(laboratorio()) as banco:
        try:
            login_antes(banco, "D'Oeste", "aula-ficticia")
        except sqlite3.OperationalError:
            print("Antes | nome com apóstrofo causa erro de SQL")
        print("Depois | login válido aceito =", login(banco, "D'Oeste", "aula-ficticia"))
