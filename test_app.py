import sqlite3
import unittest
from unittest.mock import Mock

from app import laboratorio, login, login_antes


class TesteLogin(unittest.TestCase):
    def setUp(self):
        self.db = laboratorio()
        self.addCleanup(self.db.close)

    def test_antes_falha_com_apostrofo(self):
        with self.assertRaises(sqlite3.OperationalError):
            login_antes(self.db, "D'Oeste", "aula-ficticia")

    def test_depois_aceita_apostrofo(self):
        self.assertTrue(login(self.db, "D'Oeste", "aula-ficticia"))

    def test_login_comum(self):
        self.assertTrue(login(self.db, "Ana", "aula-ficticia"))

    def test_senha_incorreta(self):
        self.assertFalse(login(self.db, "Ana", "outra"))

    def test_nome_inexistente(self):
        self.assertFalse(login(self.db, "Bruno", "aula-ficticia"))

    def test_separa_instrucao_e_valor(self):
        banco = Mock(wraps=self.db)
        login(banco, "D'Oeste", "aula-ficticia")
        banco.execute.assert_called_once_with(
            "SELECT sal, verificador FROM usuarios WHERE nome = ?", ("D'Oeste",)
        )
