# REST Client Requests

Arquivos `.http` para executar a API pela extensao REST Client do VS Code.

Edite as variaveis no topo de cada arquivo antes de enviar requisicoes que dependem de autenticacao ou IDs existentes.

Variaveis principais:

- `baseUrl`: URL do servidor Django.
- `email`: email do usuario autenticado.
- `password`: senha do usuario autenticado.
- `profileId`, `groupId`, `topicId`, `commentId`: IDs usados nas rotas de detalhe.

Para requisicoes de escrita, crie um usuario no admin ou shell antes de usar Basic Auth.
