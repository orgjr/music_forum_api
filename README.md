# Music Forum API

Plataforma de forum para entusiastas da musica, organizada como uma API JSON em Django e Django REST Framework.

# Autenticação

Sistema de autenticação JWT (drf_simplejwt) tokens armazenados em cookies HTTPOnly

## Roadmap do usuario

1. Criar conta e autenticar.
2. Criar ou atualizar o perfil musical com nome publico, bio e generos favoritos.
3. Explorar grupos por genero, artista, cena ou tema.
4. Criar grupos para comunidades especificas.
5. Publicar topicos dentro de grupos.
6. Comentar em topicos e responder comentarios.
7. Evoluir moderacao com topicos fixados, topicos bloqueados e regras por grupo.
8. Adicionar recursos sociais, como favoritos, curtidas, mencoes e notificacoes.

## Ambientes

As configuracoes ficam em `music_forum/settings/`.

| Ambiente        | Modulo                             | Uso                                                                                     |
| --------------- | ---------------------------------- | --------------------------------------------------------------------------------------- |
| Desenvolvimento | `music_forum.settings.development` | Execucao local com SQLite, `DEBUG=True` por padrao e chave insegura de desenvolvimento. |
| Testes          | `music_forum.settings.test`        | Banco SQLite em memoria, hash de senha rapido e `DEBUG=False`.                          |
| Producao        | `music_forum.settings.production`  | Exige `SECRET_KEY`, usa `DEBUG=False` e habilita cookies seguros.                       |

O `manage.py` usa desenvolvimento por padrao. `asgi.py` e `wsgi.py` usam producao por padrao.

Variaveis uteis:

```bash
SECRET_KEY=troque-esta-chave
DEBUG=true
ALLOWED_HOSTS=localhost,127.0.0.1
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3
DB_USER=
DB_PASSWORD=
DB_HOST=
DB_PORT=
SECURE_SSL_REDIRECT=true
```

## Como rodar

Ative o ambiente virtual e aplique as migracoes:

```bash
source .venv/bin/activate
python manage.py migrate
python manage.py runserver
```

Rodar testes:

```bash
python manage.py test --settings=music_forum.settings.test
```

## Endpoints

A raiz da API lista os recursos disponiveis:

```http
GET /
```

Recursos principais:

| Recurso     | Endpoint         | Leitura anonima | Escrita             |
| ----------- | ---------------- | --------------- | ------------------- |
| Perfis      | `/api/profiles/` | Sim             | Usuario autenticado |
| Grupos      | `/api/groups/`   | Sim             | Usuario autenticado |
| Topicos     | `/api/topics/`   | Sim             | Usuario autenticado |
| Comentarios | `/api/comments/` | Sim             | Usuario autenticado |

Cada recurso exposto pelo router do DRF aceita as operacoes REST padrao:

```http
GET    /api/groups/
POST   /api/groups/
GET    /api/groups/{id}/
PUT    /api/groups/{id}/
PATCH  /api/groups/{id}/
DELETE /api/groups/{id}/
```

Os endpoints retornam JSON e tambem podem ser navegados pela interface browsable do Django REST Framework em desenvolvimento.

## Exemplos de payload

Criar perfil:

```json
{
  "display_name": "Jazz Listener",
  "bio": "Coleciona discos e recomenda albuns.",
  "favorite_genres": "jazz, soul, blues"
}
```

Criar grupo:

```json
{
  "name": "Rock Progressivo",
  "slug": "rock-progressivo",
  "description": "Discussao sobre albuns, bandas e shows."
}
```

Criar topico:

```json
{
  "group": 1,
  "title": "Melhores lancamentos do mes",
  "body": "Quais discos voces estao ouvindo agora?"
}
```

Criar comentario:

```json
{
  "topic": 1,
  "parent": null,
  "body": "Esse album tem uma producao excelente."
}
```

Crie um superusuario localmente:

```bash
python manage.py createsuperuser
```
