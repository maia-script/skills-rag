# Síntese opcional com um modelo local

A busca funciona sem modelo. A opção `--llm-local PORTA` acrescenta um plano curto à orientação recuperada. O identificador `[1]` aponta para a primeira etapa da resposta e `[2]` para a segunda. A numeração independe do número da linha no manifesto.

## Experimentar

Use um servidor de confiança. O modelo receberá parte do pedido, do catálogo, das dependências, das instruções e dos trechos recuperados. Confira se esses dados podem ser usados no servidor escolhido. O cliente conecta somente a `127.0.0.1`, sem proxies ou redirecionamentos. O operador controla os logs e as permissões do servidor.

Para reproduzir o teste, tenha o `llama-server` do llama.cpp no PATH e o modelo `Qwen3.5-2B-Q4_K_M.gguf` já disponível no computador. Com a porta 8080 livre, execute em um terminal na pasta do arquivo GGUF.

```sh
llama-server --offline --host 127.0.0.1 --port 8080 -m "Qwen3.5-2B-Q4_K_M.gguf" -c 8192 -np 1 --no-webui --reasoning off --no-mmproj -ngl 0 -t 4
```

Aguarde a inicialização. O endereço `http://127.0.0.1:8080/health` deve responder com HTTP 200. Em outro terminal, na raiz deste repositório, rode o comando abaixo.

```sh
python ferramentas/buscar.py --llm-local 8080 --json "mapeie o projeto e explique o impacto do PR"
```

Confira `sintese` e `etapas`. Nesse exemplo, a primeira orientação deve se referir ao mapeamento do projeto e a segunda à análise das mudanças. Verifique a correspondência das frases com `etapas[0]` e `etapas[1]`, incluindo `citacao`, `estado_fonte`, `dependencias` e as linhas dos trechos. Depois do teste, encerre o servidor com Ctrl+C no terminal em que o iniciou. A ferramenta de busca não inicia, instala ou encerra servidores.

## Contrato para outro agente

Use a função `sintetizar(pedido, etapas, porta=8080)` de [gerar.py](../ferramentas/gerar.py) com as etapas da resposta do motor. A função devolve texto. Preserve a resposta completa junto da síntese para que o leitor confira as fontes.

- Use de uma a três etapas com ID, uso e citação. Uma fonte bloqueada impede a síntese. Quando o estado for `somente_catalogo`, o manifesto ainda precisa ser conferido.
- O cliente limita o pedido a 900 bytes UTF-8. Por etapa, inclui no máximo três trechos, com até 520 bytes de texto de cada um. A requisição inteira aceita até 20.000 bytes. Para ler uma tabela ou um exemplo de código completo, consulte a referência original.
- A chamada usa `POST /v1/chat/completions` com saída JSON estruturada, sem streaming e sem ferramentas. O servidor deve aceitar o formato de esquema do llama.cpp e o nome de modelo `local`. O limite de geração é de 384 tokens. A leitura da resposta aceita até 64 KiB com tempo limite de 90 segundos por operação de rede.
- O cliente exige exatamente uma frase por etapa. Rejeita citações duplicadas, ausentes ou extras, respostas truncadas, chamadas de ferramentas e diversos padrões de alegação de sucesso. Esses filtros verificam a forma do plano. Compare o sentido de cada ação com a fonte antes de agir. Uma síntese nunca comprova execução nem concede permissões.
- Em caso de `ValueError` ou `OSError`, preserve a orientação recuperada e registre a indisponibilidade da síntese. Pelo terminal, repita a consulta sem `--llm-local`. A suíte abaixo verifica o cliente com respostas simuladas, sem servidor.

```sh
python -B -m unittest discover -s testes -p test_gerar.py -v
```
