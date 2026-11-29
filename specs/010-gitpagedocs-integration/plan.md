# Plano — documentação pública com GitPageDocs

## Arquitetura e decisão
Usar configuração local pequena em `gitpagedocs/` e o baseline do runtime 0.0.33 para controles visuais. Não executar o gerador de scaffold no repositório: ele acrescentaria páginas de demonstração alheias à biblioteca e ao Studio. Manter `docs/` e README como fontes detalhadas; as novas páginas são entradas concisas que apontam para essas fontes públicas.

## Implementação
1. Criar contrato de site com nome, projeto, idioma, versão documental e layouts oficiais da tag v0.0.33.
2. Criar catálogo da versão 1.0.0 com três rotas: visão geral, arquitetura e operação/validação. Cada rota terá PT/EN/ES e item de menu correspondente.
3. Redigir nove páginas Markdown específicas do repositório a partir de README, docs/architecture.md, docs/security.md, docs/testing.md e docs/validation.md. Separar claramente resultados reais da simulação.
4. Criar workflow Pages independente do CI. Clonar a tag v0.0.33, copiar apenas `gitpagedocs/`, aplicar o guard para `GITPAGEDOCS_REPOSITORY_SEARCH=false` em Actions, instalar com lockfile e exportar em `/<repository>/`.
5. Testar o contrato primeiro em RED e depois em GREEN. Validar JSON, caminhos, workflow com actionlint, diff, MCP e build/deploy do Pages. Arquivos Markdown/JSON/YAML usam analisadores adequados porque o Sonar de snippets não aceita essas linguagens.
6. Ajustar o validador documental somente para caminhos `gitpagedocs/docs/versions/<versão>/{pt,en,es}/*.md`: exigir H1, os três diretórios e arquivos de nomes equivalentes. Manter a regra bilíngue em `docs/` e executar regressões no CI.

## Impacto
Não há nova dependência da aplicação, API, banco ou segredo. A publicação ocorre no GitHub Actions e consome recursos apenas no build. O catálogo pequeno reduz manutenção; documentos técnicos existentes continuam acessíveis como fonte detalhada.
