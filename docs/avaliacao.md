# Avaliação e limites

## O que foi medido

Cada pedido contém um identificador esperado. O acerto na primeira posição mede a escolha inicial. O acerto entre as três primeiras mede se um agente que compare três opções encontra a correta. As consultas de avaliação usam um banco temporário, sem manifestos instalados. Assim o resultado não depende de um perfil pessoal.

| Lote | Momento da medição | FTS5 · 1º / até 3º | FTS5 + E5 · 1º / até 3º |
| --- | --- | ---: | ---: |
| [Ajuste](../testes/consultas.jsonl) · 24 | Regressão do guia | 24 / 24 | 24 / 24 |
| [Paráfrases](../testes/ineditas.jsonl) · 30 | Antes de revisar os erros do lote | 21 / 25 | 24 / 26 |
| [Reserva](../testes/reserva.jsonl) · 30 | Antes de revisar os erros da reserva | 17 / 23 | 20 / 26 |
| Três lotes · 84 | Após incorporar os termos revistos | 84 / 84 | 84 / 84 |

As medidas iniciais correspondem a momentos diferentes do desenvolvimento. Os dois lotes adicionais foram redigidos separadamente da implementação. Os termos foram refinados após cada avaliação, inclusive a reserva. As 84 questões são hoje um teste de regressão. O acerto final não estima a precisão em tarefas novas. Para a próxima medição, registre outra amostra e os alvos antes de consultar o ranking.

## Como reproduzir

```sh
python -I ferramentas/verificar.py --detalhes
python -I ferramentas/paginas.py --check
python -I ferramentas/verificar.py --detalhes --e5
```

O último comando requer o modelo [configurado](../README.md). A métrica de tempo inclui as buscas em um motor já aberto. Ela exclui inicialização, download e geração. O verificador executa a suíte, exige aprovação dos casos do guia e imprime separadamente os dois lotes complementares.

## Evidência de integração

- Os 589 IDs passaram na recuperação exata e no filtro incompatível. Existem 501 marcações manuais e 88 políticas a conferir.
- Na máquina de referência, 589 cópias locais geraram 9.108 trechos. A validação das 589 versões públicas gerou 9.129. Houve 67 diferenças de hash entre versões. Uma máquina sem fontes começa apenas com as fichas.
- A reconstrução usa linhas inclusivas. Cercas de código e tabelas indivisíveis podem superar o tamanho-alvo de 300–600 tokens aproximados. A síntese limita o volume de texto por etapa.
- O teste real de síntese com Qwen3.5-2B e llama.cpp usou um pedido de Laravel e outro de grafo com revisão de PR. As referências numéricas foram cruzadas com as etapas. O verificador de formato não garante a correção semântica de uma resposta gerada.
- A suíte cobre perfil ausente, hash divergente, troca e remoção de arquivo, política, UTF-8, caminhos inválidos, consulta composta, fonte indisponível, integração HTTP simulada e geração determinística das páginas. A execução operacional das 589 skills e a disponibilidade das contas externas ficam fora deste teste.

## Índice e revisão

A recuperação textual usa BM25 sobre identificador, uso, intenções e área. O modo E5 gera um vetor por descrição enriquecida, aplica média com máscara e normalização L2. O produto interno mede a similaridade. A fusão soma `1 / (60 + posição)` para cada lista. A reordenação incorpora a força da evidência lexical, termos do ID e correspondências nas seções. O agrupamento reduz a repetição de opções na mesma família.

Cada arquivo é lido como UTF-8 após a validação do caminho e do SHA-256. O leitor reconhece o subconjunto de YAML necessário à edição, sem executar construtores. O banco registra o caminho relativo, hash e intervalo de cada trecho. Compare a revisão anterior com a proposta, inclusive `agents/openai.yaml`, antes de aceitar um novo hash. Faça a revisão de permissões separadamente das instruções. Rode o indexador, regenere as páginas e compare os testes antes de publicar.
