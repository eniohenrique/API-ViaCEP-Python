import io
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from urllib.error import URLError
from unittest.mock import Mock
from main import consultar_cep, normalizar_cep, salvar_endereco


class ViaCepTests(unittest.TestCase):
    def test_normalizacao(self):
        self.assertEqual(normalizar_cep('01001-000'), '01001000')

    def test_cep_invalido(self):
        for cep in ('123', 'abcdefgh', '123456789'):
            with self.subTest(cep=cep), self.assertRaises(ValueError):
                normalizar_cep(cep)

    def test_consulta_com_resposta_simulada(self):
        abrir = Mock(return_value=io.BytesIO(json.dumps({'cep': '01001-000', 'logradouro': "Praça d'Água"}).encode()))
        dados = consultar_cep('01001000', abrir)
        self.assertEqual(dados['cep'], '01001-000')
        self.assertEqual(dados['bairro'], '')
        abrir.assert_called_once_with('https://viacep.com.br/ws/01001000/json/', timeout=10)

    def test_cep_nao_encontrado(self):
        with self.assertRaisesRegex(ValueError, 'não encontrado'):
            consultar_cep('01001000', Mock(return_value=io.BytesIO(b'{"erro": true}')))

    def test_falha_de_rede(self):
        with self.assertRaises(RuntimeError):
            consultar_cep('01001000', Mock(side_effect=URLError('offline')))

    def test_persistencia_parametrizada(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / 'teste.db'
            dados = {'cep': '01001-000', 'logradouro': "Praça d'Água"}
            salvar_endereco(dados, caminho)
            salvar_endereco(dados, caminho)
            with sqlite3.connect(caminho) as banco:
                self.assertEqual(banco.execute('SELECT logradouro FROM viaCEP').fetchall(), [("Praça d'Água",), ("Praça d'Água",)])


if __name__ == '__main__':
    unittest.main()
