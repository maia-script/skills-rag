# Trabalho com a biblioteca

Leia [skills/SKILL.md](skills/SKILL.md) primeiro. É a entrada única para qualquer agente. Use os nomes exatos do catálogo. Uma consulta no GitHub funciona sem instalação.

## Para contribuir

- Edite os dados em `catalogo/`. Regenere as dez páginas com `python -I ferramentas/paginas.py`.
- Confira `python -I ferramentas/verificar.py` e `python -I ferramentas/paginas.py --check`. Para comparar abordagens, mantenha o mesmo conjunto de consultas e registre a revisão.
- Não inclua `.local/`, conteúdo privado do perfil, conversas, tokens, pesos ou cópias de terceiros em commits.
- Antes de mudar uma origem, confira revisão, licença, diferenças de instruções, política e dependências. Atualize hashes apenas após a revisão.

## Trabalho em dupla

Um agente prepara a mudança em uma branch. O revisor trabalha sobre um commit específico e reproduz os testes em outra cópia. Cada um pode usar o mesmo [formato de passagem](docs/colaboracao.md). Evite editar simultaneamente os mesmos arquivos.
