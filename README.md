# blackCat
Programa em Python para execução de scripts MSSQL em diversos servidores e bases.

# Estrutura do Projeto

D:\Projetos\Python\litleBlackCat\
├───.gitignore
├───main.py
├───README.md
├───repos.py
├───__pycache__\
│   ├───repos.cpython-312.pyc
│   └───repos.cpython-313.pyc
├───.vscode\
│   └───launch.json
├───configuracao\
│   ├───alvo.txt
│   └───config.json
├───executar\
├───fila
│   └───tabelas_inovacao.sql
├───logs\
└───modelos\
    ├───generico.py
    └───__pycache__\
        ├───generico.cpython-312.pyc
        └───generico.cpython-313.pyc

# Entendimento da Aplicação

## Propósito

A aplicação, "blackcat", é uma ferramenta de linha de comando para executar scripts SQL localizados no diretório `executar` em múltiplos bancos de dados SQL Server.

## Funcionalidade Principal

1.  **Carregamento de Configuração:**
    *   Lê `configuracao/config.json` para obter textos da interface do usuário e o caminho para um arquivo CSV com detalhes de conexão de banco de dados.
    *   `modelos/generico.py` define a classe `Conexao` para modelar uma conexão de banco de dados (ambiente, cliente, servidor, etc.).
    *   A função `carregar_bases` em `repos.py` lê o arquivo CSV e popula uma lista de objetos `Conexao`.

2.  **Interface de Linha de Comando (CLI):**
    *   A função `aplicativo` em `repos.py` apresenta um menu ao usuário.
    *   O menu lista os ambientes disponíveis com base nas conexões de banco de dados carregadas.
    *   O usuário pode escolher executar scripts em todos os bancos de dados ("T"), em um ambiente específico, listar as conexões ("L") ou sair ("S").

3.  **Execução de Scripts:**
    *   A função `executar_script` em `repos.py` itera através dos arquivos no diretório `executar`.
    *   Para cada arquivo, lê o conteúdo do script SQL.
    *   A função `Executar` usa `pyodbc` para se conectar ao banco de dados e executar o script.
    *   Após a execução, o usuário é solicitado a mover o arquivo SQL para o diretório `executado`.

4.  **Logging:**
    *   A aplicação registra suas ações em um arquivo de log com data no diretório `logs`.

## Descrição dos Arquivos

*   `main.py`: Ponto de entrada da aplicação.
*   `repos.py`: Contém a lógica principal da aplicação.
*   `modelos/generico.py`: Define a classe `Conexao`.
*   `configuracao/config.json`: Arquivo de configuração.
*   `configuracao/alvo.txt`: Contém uma query SQL, mas seu uso direto não é evidente no código principal.
*   `executar/`: Diretório para colocar os scripts SQL a serem executados.
*   `executado/`: Diretório para onde os scripts executados são movidos.
*   `logs/`: Diretório para armazenar os arquivos de log.