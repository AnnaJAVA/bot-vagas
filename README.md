# Bot de Vagas

Bot em Python que busca vagas de Java na Gupy e avisa no Discord quando aparece uma nova.

## O que ele faz
- Busca vagas na Gupy
- Filtra júnior e estágio, remotas ou em Fortaleza
- Ignora vagas exclusivas para PcD
- Não repete vaga já enviada (SQLite)
- Envia título, link e modelo de trabalho para um canal do Discord

## Por que criei
Para praticar Python com um problema real: acompanhar vagas de início de carreira.

## Tecnologias
Python, requests, SQLite, python-dotenv e webhook do Discord.

## Como rodar
```
pip install -r requirements.txt
python main.py
```

## Configuração
Crie um arquivo `.env` na pasta do projeto:
```
WEBHOOK_URL=link_do_seu_webhook
```

## Execução automática
Uso o Agendador de Tarefas do Windows, disparando ao fazer logon.

## Limitações
- A busca usa um endereço da Gupy sem documentação oficial, que pode mudar
- Analisa só os primeiros 100 resultados