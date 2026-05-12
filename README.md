# Oficina Mecânica CLI

Sistema de gerenciamento de oficina mecânica desenvolvido em Python com SQLAlchemy, focado em organização de código, arquitetura em camadas e operações CRUD com persistência em banco de dados.


## Visão geral

Aplicação de linha de comando (CLI) para gerenciamento de veículos e suas manutenções, simulando um fluxo simples de sistema backend com banco relacional.

O projeto foi construído com foco em boas práticas de estruturação, separação de responsabilidades e uso de ORM.


## Funcionalidades

### Veículos

* `Cadastro de veículos`
* `Listagem geral`
* `Atualização de dados`
* `Remoção de registros`

### Manutenções

* `Registro de manutenção por veículo`
* `Histórico de serviços`
* `Cálculo de gastos por veículo`


## Arquitetura

O projeto segue uma separação por responsabilidade:

* `database/   → conexão e criação do banco` 
* `models/      → definição das entidades (ORM)`
* `services/    → regras de negócio e CRUD`
* `menus/       → interface de interação (CLI)`
* `utils/       → validações e helpers`
* `main.py      → ponto de entrada da aplicação`


# Decisões técnicas

* Uso de SQLAlchemy como ORM para abstração do SQL
* Separação entre regras de negócio e interface
* Estrutura preparada para evolução para API (FastAPI/Flask)
* Banco local SQLite para simplicidade e portabilidade
* Arquitetura inspirada em camadas (similar a projetos backend reais)


## Como executar
1. Clonar o repositório
* `git clone <repo-url>`
* `cd oficina`

2. Criar ambiente virtual
* `python -m venv .venv`
* `.venv\Scripts\activate`

3. Instalar dependências
* `pip install sqlalchemy`

4. Executar aplicação
* `python main.py`


## Exemplo de fluxo

1. Cadastrar veículo
2. Selecionar veículo
3. Registrar manutenção
4. Consultar histórico
5. Atualizar dados
6. Remover veículo


## Possíveis evoluções

- API REST com FastAPI
- Autenticação de usuários
- Dockerização do ambiente
- Testes automatizados (pytest)
- Migração para PostgreSQL
- Interface web simples


### Observação

* Projeto desenvolvido com foco em aprendizado prático de backend, arquitetura e manipulação de banco de dados com Python.