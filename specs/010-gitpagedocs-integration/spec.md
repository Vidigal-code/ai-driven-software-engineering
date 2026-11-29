# Especificação — documentação pública com GitPageDocs

## Contexto
O repositório possui README e documentação técnica bilíngue, mas ainda não possui contrato `gitpagedocs/` nem publicação de documentação por GitHub Pages. O frontend e a API permanecem aplicações independentes do visualizador. O runtime documental escolhido é GitPageDocs 0.0.33; a versão documental deste projeto é 1.0.0.

## Requisitos
- RF-DOC-001: publicar uma entrada documental própria do projeto, com arquitetura e operação, acessível em português, inglês e espanhol pelo menu do GitPageDocs.
- RF-DOC-002: cada rota e item de menu deve apontar para Markdown existente no repositório; o documento deve manter fatos verificáveis no README, nos manifests e em docs/.
- RF-DOC-003: distinguir o Engineering Workflow Studio simulado da API, autenticação, testes e saúde reais. Não publicar `.env`, credenciais, resultados inventados ou demonstrações genéricas do visualizador.
- RF-DOC-004: construir o visualizador a partir da tag v0.0.33 em workflow próprio de Pages, com permissões mínimas e busca de repositórios desativada antes da exportação estática.
- RF-DOC-005: preservar código, documentação técnica existente, configuração local, volumes e dados do projeto. O site não modifica a execução Docker da aplicação.
- RF-DOC-006: validar contrato de rotas, JSON, Markdown, workflow, build remoto e assinatura do novo commit. Falha ou ausência de execução deve ser registrada sem alegar aprovação.
- RF-DOC-007: aceitar páginas GitPageDocs localizadas em arquivos separados, com título H1 e o mesmo conjunto de nomes em PT/EN/ES por versão, preservando os dois blocos bilíngues exigidos dos demais documentos.

## Critérios de borda e segurança
Uma rota ausente em qualquer idioma impede a publicação. Links externos usam caminhos públicos do repositório; arquivos ignorados e segredos locais não entram no artefato. O workflow usa somente leitura do código e permissões necessárias para Pages. Um build de Pages com home de busca, mesmo concluído, não atende o requisito de documentação do projeto.

## Fronteira pública de teste
O contrato `gitpagedocs/config.json` + `gitpagedocs/docs/versions/1.0.0/config.json` define as rotas que o visualizador expõe. O teste lê esse contrato e verifica os destinos PT/EN/ES e seus títulos. O workflow publicado valida a exportação e o deploy reais.
