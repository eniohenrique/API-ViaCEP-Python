# ViaCEP — Python + SQLite

Consulta de endereços brasileiros por CEP com integração HTTP/JSON, validação de entrada e persistência SQLite.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)

## Funcionalidades
- Consulta HTTPS à API ViaCEP com timeout de 10 segundos.
- Validação de CEP, com ou sem hífen.
- Tratamento de CEP inexistente, falhas de rede e respostas inválidas.
- Criação automática da tabela quando necessário e persistência por SQL parametrizado.

## Execução local
Requer Python 3; não há dependências externas.

```bash
git clone https://github.com/eniohenrique/API-ViaCEP-Python.git
cd API-ViaCEP-Python
python main.py
```

Informe um CEP de oito dígitos. O banco local `sqlite.db` registra cada consulta válida, preservando os registros existentes.

## Testes
```bash
python -m unittest -v
```

A suíte cobre normalização, entrada inválida, consulta simulada, CEP inexistente, falha de rede e persistência parametrizada. Utiliza mocks HTTP e banco temporário, sem depender da rede ou do banco versionado. Os seis testes passaram localmente em Python 3.12; a consulta ao serviço real não foi testada nessa revisão.

## Estrutura
- `main.py`: integração, validação, persistência e interface de console.
- `test_main.py`: testes automatizados.
- `sqlite.db`: banco de exemplo original.

## English
A lightweight Python CLI for Brazilian postal-code lookups, with HTTPS, input validation, robust error handling, parameterized SQLite queries and automated unit tests.
