# Aceite — documentação pública com GitPageDocs

## CA-DOC-001 — navegação localizada (RF-DOC-001/002)
Dado o contrato da versão 1.0.0, quando o leitor escolhe PT, EN ou ES, visão geral, arquitetura e operação aparecem no menu com títulos do idioma e carregam Markdown existente. O teste de contrato deve falhar antes da criação e passar depois; rota ou arquivo ausente deve falhar.

## CA-DOC-002 — conteúdo fiel e seguro (RF-DOC-002/003/005)
As páginas descrevem biblioteca e Studio conforme README/docs, usam fontes públicas e diferenciam simulação de evidência real. Nenhum valor de `.env`, chave ou dado de banco entra no site. A documentação original e a aplicação permanecem intactas.

## CA-DOC-003 — Pages do projeto (RF-DOC-004)
O workflow clona a tag v0.0.32, desativa a busca de repositórios dentro de Actions antes do build, exporta sob o caminho do repositório e publica com `contents: read`, `pages: write` e `id-token: write`. O run do commit enviado precisa concluir com sucesso e a página inicial deve ser a documentação do projeto.

## CA-DOC-004 — validação e autoria (RF-DOC-006)
JSON e destinos de todas as rotas passam; actionlint e diff não mostram erros; testes/compilação aplicáveis passam ou as limitações ficam explícitas. O novo commit tem assinatura GPG válida de kauanvidigalcontato. Resultados ficam em docs/validation.md, sem marcar como aprovado o que não foi executado.

## CA-DOC-005 — validação documental localizada (RF-DOC-007)
As páginas em `gitpagedocs/docs/versions/1.0.0/{pt,en,es}/` têm H1 e pares com o mesmo nome nos três idiomas. A falta de idioma, página ou título falha. Documentos gerais sem quatro marcadores bilíngues e dois blocos `<details>` continuam falhando.
