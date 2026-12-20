# Como escolher entre skills parecidas

Abra [as famílias](../catalogo/familias.json) pelo objetivo. Cada uma reúne um roteiro comum, os critérios de escolha entre as variantes e a evidência esperada no fim. [O catálogo](../catalogo/skills.jsonl) preserva a procedência, o modo de uso e o identificador de cada variante.

## Uma consulta, uma escolha

1. Se o pedido nomeia uma skill, preserve esse ID. Para pedidos abertos, compare a entrega solicitada com o `titulo` da família.
2. Consulte `escolha` com a plataforma, a linguagem e as ferramentas disponíveis. Use `principal` como ponto de partida quando faltar uma preferência técnica.
3. Leia a ficha do membro escolhido. Respeite a invocação manual (`M`) e verifique a fonte quando o modo for desconhecido (`?`). A busca pode apresentar uma sugestão sem iniciar a execução.
4. Aplique os `passos` em conjunto com as instruções do membro compatível. Documente o que satisfaz a `validacao` e o que ainda falta. Mantenha o ID consultado na resposta.

Por exemplo, “implemente por testes o limite de tentativas em Laravel” aponta para `desenvolvimento-testado`. Selecione `laravel-tdd` pelo ambiente. Com Pest ou PHPUnit, reproduza o limite ausente, faça o teste passar e confira também a tentativa anterior ao limite. Registre os dois resultados. Em um projeto sem framework definido, comece por `test-driven-development`.

## Escopo da revisão inicial

Os 589 manifestos tinham hashes SHA-256 distintos. Ao retirar o cabeçalho YAML, `council` e `ecc-council` tinham o mesmo corpo textual. A normalização de caixa e espaços também resultou em 588 corpos distintos. Os dois IDs funcionam como alternativas para o mesmo roteiro, com modos de invocação diferentes.

A triagem comparou o vocabulário dos textos com TF-IDF e similaridade de cosseno. A revisão considerou o resultado esperado, as entradas, a plataforma e as restrições. Por exemplo, `benchmark` e `benchmark-methodology` tratam de problemas distintos. Da mesma forma, escolher uma ferramenta de linha de comando do Obsidian e redigir uma nota em Markdown pedem instruções diferentes.

As 26 famílias cobrem 83 IDs, dos quais 71 são manuais e 12 têm modo desconhecido. Os 506 restantes permanecem independentes. Numa visão agrupada do catálogo inteiro, isso corresponde a 532 opções. O ganho em cada consulta depende dos resultados recuperados.

## Índice das variantes

| Família | Principal | Outras opções |
|---|---|---|
| `conselho-decisao` | `council` | `ecc-council` |
| `plano-persistente` | `planning-with-files` | `planning-with-files-ar`, `planning-with-files-de`, `planning-with-files-es`, `planning-with-files-zh`, `planning-with-files-zht`, `secure-planning-with-files` |
| `entrevista-plano` | `interview-me` | `grill-me`, `grilling`, `grill-with-docs` |
| `transferencia-contexto` | `handoff` | `claude-handoff` |
| `desktop-nativo` | `agent-desktop` | `agent-desktop-windows`, `agent-desktop-macos`, `agent-desktop-linux` |
| `memoria-aprendizagem` | `continuous-learning-v2` | `continuous-learning` |
| `refino-prompt` | `prompt-master` | `prompt-optimizer` |
| `pesquisa-evidencias` | `research` | `research-ops`, `deep-research` |
| `investigacao-erros` | `debugging-and-error-recovery` | `diagnosing-bugs` |
| `desenvolvimento-testado` | `test-driven-development` | `tdd`, `tdd-workflow`, `laravel-tdd`, `django-tdd`, `springboot-tdd`, `quarkus-tdd` |
| `revisao-codigo` | `code-review-and-quality` | `code-review`, `flutter-dart-code-review`, `llamacpp-code-review` |
| `checagem-entrega` | `verification-loop` | `verification-before-completion`, `laravel-verification`, `django-verification`, `springboot-verification`, `quarkus-verification` |
| `controle-versoes` | `git-workflow` | `git-workflow-and-versioning` |
| `integracao-projeto` | `codebase-onboarding` | `understand-onboard`, `code-tour` |
| `medicao-desempenho` | `benchmark` | `benchmark-optimization-loop`, `performance-optimization` |
| `auditoria-navegador` | `browser-qa` | `browser-testing-with-devtools` |
| `acessibilidade-interface` | `accessibility` | `accessibility-engineering`, `frontend-a11y` |
| `acabamento-interface` | `impeccable` | `design-taste-frontend`, `frontend-design-direction`, `unslop`, `make-interfaces-feel-better` |
| `revisao-movimento` | `review-animations` | `improve-animations`, `find-animation-opportunities`, `remove-animations` |
| `animacao-react` | `motion-foundations` | `motion-patterns`, `motion-advanced` |
| `video-lancamento` | `brag` | `brag-slim` |
| `gravacao-demonstracao` | `ui-demo` | `llamacpp-ui-demo` |
| `layout-aula` | `page-clone` | `style-clone` |
| `diagnostico-seo` | `seo-audit` | `seo` |
| `conteudo-social` | `social` | `content-engine`, `crosspost` |
| `aprendizado-codigo` | `understand-chat` | `understand-explain` |

## Como estender a curadoria

1. Compare os manifestos como texto, sem executar comandos. Registre diferenças de entrada, saída, ferramentas e modo de uso. Para reconhecer uma cópia idêntica, compare primeiro os hashes dos arquivos completos. A igualdade do corpo isolado ainda exige revisar o cabeçalho.
2. Agrupe apenas variantes que compartilham a mesma entrega e um roteiro verificável. Se uma skill depende do resultado de outra, trate as duas como etapas separadas.
3. Adicione uma chave curta exclusiva em `catalogo/familias.json`. Escreva uma orientação própria, inclua o principal em `membros` e dê a cada ID um critério específico em `escolha`. Um ID só pode pertencer a uma família.
4. Atualize o índice desta página e inclua um caso positivo e um negativo em [test_familias.py](../testes/test_familias.py). Verifique a busca por nome exato e por uma tarefa descrita em linguagem natural.

Rode a verificação a partir da raiz do repositório.

```sh
python -m unittest discover -s testes -p test_familias.py -v
```
