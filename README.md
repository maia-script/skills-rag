# Skills RAG

**589 skills · 10 áreas · 24 repositórios de origem**

Descreva o que precisa fazer. A busca sugere uma skill, explica a escolha e aponta onde conferir as instruções. O catálogo funciona em português. Os manifestos preservam o idioma e a versão de origem.

**[Abrir o guia do agente](skills/SKILL.md)** · [Ver as fusões](docs/fusoes.md) · [Conferir a avaliação](docs/avaliacao.md) · [Trabalhar com outro agente](docs/colaboracao.md)

## Use pelo link

Cole este pedido em um agente que consiga ler páginas públicas. Troque a última frase pela sua tarefa.

> Leia https://raw.githubusercontent.com/maia-script/skills-rag/main/skills/SKILL.md e escolha a skill adequada. Abra o manifesto da revisão indicada, confira os pré-requisitos e aplique as orientações pertinentes ao meu pedido. Cite o ID, a fonte e os testes que realizou. Quero mapear meu projeto e avaliar o impacto de um PR.

O acesso de leitura é público. Para agir sobre um projeto, o agente precisa dos arquivos, ferramentas e permissões adequados. Se o cliente só abrir um arquivo por vez, comece pela área abaixo e siga o link do ID.

| Área | Skills | Exemplos |
| --- | ---: | --- |
| [Agentes](skills/categorias/agentes.md) | 106 | Memória, contexto, MCP, coordenação |
| [Código](skills/categorias/codigo.md) | 98 | Arquitetura, APIs, Laravel, frontend |
| [Qualidade](skills/categorias/qualidade.md) | 72 | Testes, revisão, verificação de entrega |
| [Marketing](skills/categorias/marketing.md) | 72 | Campanhas, experimentos, conversão |
| [Conhecimento](skills/categorias/conhecimento.md) | 62 | Obsidian, documentação, aulas |
| [Audiovisual](skills/categorias/audiovisual.md) | 41 | Edição, legendas, demonstrações |
| [Dados](skills/categorias/dados.md) | 40 | Pesquisa, bancos, aprendizado de máquina |
| [Design](skills/categorias/design.md) | 37 | Interface, movimento, acessibilidade |
| [Operações](skills/categorias/operacoes.md) | 35 | Documentos, projetos, estoque |
| [Sistemas](skills/categorias/sistemas.md) | 26 | Git, deploy, contêineres, redes |

## Use no terminal

Requer Python 3.10+ com SQLite FTS5. O modo básico usa a biblioteca padrão. Rode a partir da raiz do clone.

```sh
git clone https://github.com/maia-script/skills-rag.git
cd skills-rag
python -I ferramentas/buscar.py "quero comparar três versões de uma interface"
python -I ferramentas/buscar.py "testes Pest no Laravel" --categoria qualidade --json
python -I ferramentas/buscar.py "mapeie o projeto e explique o impacto do PR"
```

Uma consulta exata como `emil-prototype` retorna somente aquele ID. Para “quero um protótipo”, a resposta pede que você escolha entre comparar telas e validar lógica.

### Leia uma fonte com linhas verificadas

```sh
python -I ferramentas/buscar.py laravel-plugin-discovery --sem-perfil --obter --secoes
python -I ferramentas/buscar.py laravel-plugin-discovery --sem-perfil --linhas 20 32
python -I ferramentas/buscar.py laravel-plugin-discovery --sem-perfil --json
```

O primeiro comando baixa apenas o manifesto fixado por commit e valida o SHA-256. Os dois seguintes reutilizam a cópia local. A consulta aponta para LaraPlugins MCP, `SearchPluginTool` e `GetPluginDetailsTool`. Verifique se estão conectados antes de pesquisar pacotes.

Sem `--obter`, a consulta usa dados locais. Sem `--sem-perfil`, uma instalação no caminho cadastrado do perfil tem prioridade. Uma divergência bloqueia essa cópia. Consulte [versões, licenças e dependências](docs/origens.md).

### Como a busca decide

1. O [catálogo](catalogo/skills.jsonl) delimita as 589 entradas. Cada ID possui [vocabulário de recuperação](catalogo/sinonimos.json), [requisitos](catalogo/requisitos.json) e [revisão de origem](catalogo/origens.json).
2. SQLite FTS5 pontua nome, objetivo e termos relacionados. Se houver manifestos verificados, o índice permite recuperar também o texto das seções. `--e5` combina o ranking textual e vetores multilíngues.
3. A busca agrupa variantes e mostra até cinco opções por etapa. Há [26 famílias](catalogo/familias.json) com 83 IDs e 506 IDs independentes. A seleção mantém o membro especializado, como `laravel-tdd`, e reaproveita o fluxo da família. Também há [23 roteiros individuais](catalogo/roteiros.json).
4. O agente recebe critérios de escolha, pré-requisitos e até três trechos citados por etapa. A saída padrão é um roteiro. Um [modelo local opcional](docs/geracao.md) pode sintetizá-lo. A CLI de consulta não instala nem executa as skills.

### Ative a busca vetorial opcional

Em um ambiente virtual com Python 3.12, instale as dependências e baixe uma vez os dois arquivos do modelo E5. Confira espaço para cerca de 136 MB além das dependências. O utilitário valida os hashes antes de carregar o modelo.

```sh
python -m pip install -r requirements-e5.txt
python -I ferramentas/vetores.py --baixar
python -I ferramentas/indexar.py --e5
python -I ferramentas/buscar.py "comparar o efeito das mudanças do PR" --e5 --json
python -I ferramentas/verificar.py --e5
```

A inferência usa CPU local. Para executar sem modelo, omita `--e5`. Para combinar vetores e síntese, acrescente `--llm-local 8080` com o [servidor local configurado](docs/geracao.md).

### Reindexe e teste

```sh
python -I ferramentas/indexar.py
python -I ferramentas/verificar.py --detalhes
python -I ferramentas/paginas.py --check
```

`indexar.py` revalida os arquivos presentes e invalida os alterados ou removidos. Aceita uma lista de IDs para atualização parcial. O cache SQLite, fontes baixadas e pesos ficam em `.local/`, fora do Git. Para atualizar as páginas de categoria, execute `python -I ferramentas/paginas.py`.

**English** — Start with [skills/SKILL.md](skills/SKILL.md), pick a category and follow a pinned source link. For structured retrieval run `python -I ferramentas/buscar.py "your task" --json`. Add `--sem-perfil --obter` to fetch and verify the selected public manifest. Read access alone does not grant permission to run scripts or use connected accounts.
