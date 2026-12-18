"""Consulta ViaCEP com persistência local em SQLite."""
import json
import re
import sqlite3
from contextlib import closing
from urllib.error import URLError
from urllib.request import urlopen

CAMPOS = ('cep', 'logradouro', 'complemento', 'bairro', 'localidade', 'uf', 'ibge', 'gia', 'ddd', 'siafi')


def normalizar_cep(valor):
    """Aceita CEP com ou sem hífen e valida o formato."""
    cep = valor.strip().replace('-', '')
    if not re.fullmatch(r'[0-9]{8}', cep):
        raise ValueError('Informe um CEP com oito dígitos.')
    return cep


def consultar_cep(valor, abrir=urlopen):
    cep = normalizar_cep(valor)
    try:
        with abrir(f'https://viacep.com.br/ws/{cep}/json/', timeout=10) as resposta:
            dados = json.load(resposta)
    except (URLError, TimeoutError, ValueError, OSError) as erro:
        raise RuntimeError('Não foi possível consultar o ViaCEP.') from erro
    if not isinstance(dados, dict):
        raise RuntimeError('Resposta inesperada do ViaCEP.')
    if dados.get('erro') in (True, 'true'):
        raise ValueError('CEP não encontrado.')
    if not dados.get('cep'):
        raise RuntimeError('Resposta do ViaCEP sem CEP.')
    return {campo: str(dados.get(campo) or '') for campo in CAMPOS}


def salvar_endereco(dados, caminho='sqlite.db'):
    # Mantém a tabela original e não remove registros anteriores.
    with closing(sqlite3.connect(caminho)) as banco, banco:
        banco.execute('''CREATE TABLE IF NOT EXISTS viaCEP (
            id_via_cep INTEGER PRIMARY KEY AUTOINCREMENT,
            cep TEXT NOT NULL, logradouro TEXT, complemento TEXT, bairro TEXT,
            localidade TEXT, uf TEXT, ibge TEXT, gia TEXT, ddd TEXT, siafi TEXT
        )''')
        banco.execute('''INSERT INTO viaCEP
            (cep, logradouro, complemento, bairro, localidade, uf, ibge, gia, ddd, siafi)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''', tuple(dados.get(c, '') for c in CAMPOS))


def main():
    try:
        dados = consultar_cep(input('Digite o CEP para a consulta: '))
        for campo in CAMPOS:
            print(f'{campo.upper()}: {dados[campo]}')
        salvar_endereco(dados)
        print('Endereço registrado no SQLite.')
        return 0
    except (ValueError, RuntimeError, sqlite3.Error) as erro:
        print(f'Erro: {erro}')
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
