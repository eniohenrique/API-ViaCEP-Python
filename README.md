# ViaCEP — Python + SQLite

Exemplo de integração de API REST com Python, consultando endereços brasileiros por CEP e persistindo dados em uma base SQLite.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)

## Fluxo
1. Recebe um CEP de oito caracteres no console.
2. Consulta o serviço ViaCEP com Requests e interpreta a resposta JSON.
3. Exibe informações de endereço e tenta gravá-las na tabela `viaCEP`.

## Estrutura
- `main.py`: consulta, apresentação de campos e persistência.
- `sqlite.db`: banco de dados local do exemplo.

## Execução local
```bash
git clone https://github.com/eniohenrique/API-ViaCEP-Python.git
cd API-ViaCEP-Python
python -m pip install requests
python main.py
```

## Limitações conhecidas
O exemplo original usa uma chave JSON incorreta (`autnresponse` em vez de `cep`) e pode interromper a execução para CEPs válidos. A persistência também precisa de consultas parametrizadas. Antes de usar o projeto, revise essas questões, a estrutura da tabela e adicione timeout e tratamento de falhas HTTP. Não foi executado nesta revisão.

## English
An educational Python CLI demonstrating REST API consumption, JSON parsing, and SQLite persistence. The original code requires the fixes documented above before reliable use.
