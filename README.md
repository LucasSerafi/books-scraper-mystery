# Web Scraping - Books to Scrape (Mystery)

Este projeto foi desenvolvido para extrair informações dos livros da categoria **Mystery** do site Books to Scrape e salvá-las em uma planilha Excel.

## Objetivo

Criar um script em Python capaz de:

- Acessar a categoria Mystery
- Coletar os seguintes dados dos livros:
  - Título
  - Preço em libra (GBP)
  - Disponibilidade
  - Avaliação convertida para número inteiro
- Gerar automaticamente um arquivo `.xlsx`
- Converter o preço para reais (BRL) utilizando uma taxa de câmbio fixa

## Tecnologias utilizadas

- Python  
- Requests  
- BeautifulSoup  
- OpenPyXL  

## Decisões técnicas

Foi utilizada a abordagem com **Requests + BeautifulSoup** porque o site possui conteúdo estático, o que permite uma solução mais simples e eficiente do que ferramentas de automação de navegador.

O código foi organizado em funções para facilitar a leitura e manutenção. Também foi adicionado tratamento de erros para evitar que o script seja interrompido caso algum elemento da página não seja encontrado.

## Como executar

Instale as dependências:

```bash
pip install -r requirements.txt
```
Execute o script:

```bash
python scraper.py
```

## Saída

O programa gera automaticamente o arquivo:

```
mystery_books.xlsx
```

A planilha contém as seguintes colunas:

- Título  
- Preço (GBP)  
- Preço (BRL)  
- Disponibilidade  
- Avaliação  

## Autor

Lucas Serafim