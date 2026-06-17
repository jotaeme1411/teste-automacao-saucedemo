# Teste Técnico - Automação Saucedemo

## Descrição

Este projeto automatiza um fluxo de compra no site Saucedemo utilizando Python e Selenium.

## Tecnologias utilizadas

- Python
- Selenium
- WebDriver Manager
- Google Chrome

## Fluxo automatizado

1. Acessa o site Saucedemo
2. Realiza login com usuário padrão
3. Adiciona os produtos "Sauce Labs Backpack" e "Sauce Labs Bike Light" ao carrinho
4. Acessa o carrinho
5. Inicia o checkout
6. Preenche nome, sobrenome e CEP
7. Finaliza o pedido
8. Captura e imprime a mensagem final de confirmação
9. Salva um screenshot da tela final

## Instalação

Instale as dependências:

```bash
pip install -r requirements.txt