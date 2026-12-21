# Calculadora Simples em Python

## 1. Sobre o projeto

Este projeto consiste em uma calculadora simples desenvolvida em Python. O programa permite que o usuario escolha uma operacao matematica e informe dois numeros para realizar o calculo.

As operacoes disponiveis sao:
- Soma
- Subtracao
- Divisao
- Multiplicacao

O programa tambem verifica se o segundo numero e zero antes de realizar uma divisao, evitando uma divisao por zero.

## 2. Arquivos do projeto

- `main.py`: contem o codigo-fonte da calculadora.
- `executar.sh`: script de terminal utilizado para iniciar o programa.
- `README.md`: documentacao com a descricao do projeto e as instrucoes de uso.

## 3. Requisitos

Para executar o projeto, e necessario ter:
- Python 3 instalado.
- Um terminal ou prompt de comando.
- Git Bash, Linux ou macOS para executar o arquivo `.sh`.

## 4. Como executar o arquivo .sh

1. Baixe ou clone este repositorio para o computador.
2. Abra o terminal na pasta do projeto.
3. No Linux ou macOS, conceda permissao de execucao ao script com o comando:

   ```bash
   chmod +x executar.sh
   ```

4. Execute o script com:

   ```bash
   ./executar.sh
   ```

No Windows, abra a pasta pelo Git Bash e execute `bash executar.sh`. O Python 3 deve estar instalado e disponivel no terminal como `python3`.

Como alternativa, o programa pode ser iniciado diretamente com:

```bash
python3 main.py
```

## 5. Explicacao do codigo Python

O arquivo `main.py` foi organizado em etapas:

1. **Apresentacao das opcoes:** os comandos `print()` exibem na tela as quatro operacoes matematicas disponiveis.
2. **Escolha da operacao:** o comando `input()` recebe a opcao digitada pelo usuario, e `int()` converte a resposta para numero inteiro.
3. **Entrada dos valores:** duas entradas `input()` recebem os numeros que serao utilizados no calculo. A funcao `int()` converte esses valores para inteiros.
4. **Condicionais:** as estruturas `if`, `elif` e `else` verificam qual operacao foi selecionada e executam o calculo correspondente.
5. **Tratamento da divisao por zero:** antes de dividir, o programa verifica se `y != 0`. Se o segundo numero for zero, apresenta uma mensagem de erro em vez de realizar a divisao.
6. **Exibicao do resultado:** `print()` mostra o resultado da operacao ou uma mensagem informando que a opcao e invalida.

## 6. Exemplo de utilizacao

Se o usuario escolher a opcao `1` (Soma) e informar os numeros `10` e `5`, o programa apresentara:

```text
Soma: 15
```

Se escolher a opcao `3` (Divisao) e informar `10` e `0`, o programa apresentara:

```text
Erro: divisao por zero nao e permitida.
```

## 7. Objetivo educacional

O projeto tem como objetivo praticar conceitos iniciais de programacao em Python, como:
- Entrada e saida de dados (`input()` e `print()`).
- Conversao de tipos (`int()`).
- Operadores matematicos.
- Estruturas condicionais (`if`, `elif` e `else`).
- Verificacao de uma condicao para evitar divisao por zero.
- Execucao de um programa Python por meio de um script de terminal (`.sh`).

## 8. Autoria

Projeto desenvolvido como atividade pratica de programacao em Python.
