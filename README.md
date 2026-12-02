# API de Jogos

Trabalho final da disciplina de Programação para Internet. O projeto é um catálogo de jogos que permite cadastrar, listar, alterar e excluir jogos. A API foi desenvolvida com Django, SQLite e JsonResponse, e a página usa JavaScript com fetch, sem recarregar.

## Como rodar

É necessário ter Python 3.10 ou superior instalado (recomendado 3.12 ou 3.13). Abra o terminal na pasta que contém o arquivo `manage.py`.

```bat
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata dados.json
python manage.py runserver
```

No PowerShell, a ativação é ` .\venv\Scripts\Activate.ps1` (sem o espaço inicial). Se a política de execução bloquear, use o Prompt de Comando (CMD). No Linux/macOS, use `source venv/bin/activate`.

O arquivo `dados.json` contém três jogos de teste e o usuário administrador. Execute `loaddata` apenas na primeira instalação em um banco novo, pois ele repõe os registros da amostra. O arquivo `db.sqlite3` é criado localmente e não vai para o GitHub.

- Página: http://127.0.0.1:8000/
- API: http://127.0.0.1:8000/api/jogos/
- Admin: http://127.0.0.1:8000/admin/

## Admin

- Usuário: `admin`
- Senha: `Jogos@2026`

As credenciais são exclusivamente para teste local.

## Model

O model Jogo possui título (texto), plataforma (texto), ano (inteiro) e concluído (booleano). O ID é criado automaticamente pelo Django.

## Rotas da API

| Método | URL | Descrição | Respostas |
| --- | --- | --- | --- |
| GET | `/api/jogos/` | Lista todos os jogos | 200 |
| POST | `/api/jogos/` | Cadastra um jogo | 201, 400 |
| GET | `/api/jogos/<id>/` | Busca um jogo | 200, 404 |
| PUT | `/api/jogos/<id>/` | Altera um jogo | 200, 400, 404 |
| DELETE | `/api/jogos/<id>/` | Exclui um jogo | 204, 404 |

Métodos não aceitos retornam 405. A API também valida JSON inválido e campos obrigatórios. O PUT permite enviar somente os campos que se deseja alterar, mantendo os demais valores.

Exemplo de POST:

```json
{"titulo": "Portal 2", "plataforma": "PC", "ano": 2011, "concluido": false}
```

Exemplo de PUT:

```json
{"concluido": true}
```

## Testes

Com o ambiente virtual ativo, execute `python manage.py test`. Os testes verificam o cadastro, as consultas, a alteração, a exclusão, o admin e os erros da API. Também é possível testar diretamente pela página inicial: cadastrar um jogo, marcar como concluído, voltar para pendente e excluir. Tente cadastrar sem preencher um campo para visualizar a mensagem da API.

## Observação

Projeto acadêmico para execução local. Assim como na apostila, as views da API usam `csrf_exempt` para permitir os testes com fetch. Não é destinado à publicação em produção sem autenticação e ajustes de segurança.
