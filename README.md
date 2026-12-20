# Controle de gastos

Programa simples em Python para registrar gastos do dia a dia pelo terminal.
Os dados ficam salvos em um arquivo `gastos.csv`, criado automaticamente
na primeira vez que um gasto é adicionado.

## Como usar

```bash
python gastos.py
```

O menu permite adicionar um gasto (descrição, categoria e valor) e ver um
resumo com o total por categoria e o total geral.

## Testes

```bash
python -m pytest
```

Projeto feito para praticar manipulação de arquivos CSV e organização de
funções em Python.
