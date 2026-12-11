# Padrão de evidências e auditoria

## Princípio
Uma afirmação deve ser sustentada pelo tipo de evidência adequado ao comportamento. Intenção, código, build e processo ativo não substituem prova de execução real.

## Registro mínimo por verificação

| Campo | Conteúdo |
|---|---|
| task_id | identificador não sensível da tarefa |
| fase | F0–F6 ou etapa equivalente |
| timestamp | data/hora com fuso |
| alvo | projeto/serviço/ambiente sem segredo |
| comando_ou_acao | comando exato ou ação executada, com argumentos sensíveis redigidos |
| executor | ferramenta/versão ou mecanismo utilizado |
| exit_code | código real, quando aplicável |
| resultado | trecho conciso de stdout/stderr, status e corpo |
| teste | nome, versão e resultado |
| evidência | caminho/ID/hash de artefato, se existir |
| decisao | passou, falhou, parcial, desconhecido e motivo |

## Regras
1. Preserve saída bruta em local controlado quando necessário; no relatório, inclua apenas trecho relevante.
2. Redija tokens, senhas, cookies, chaves, dados pessoais e parâmetros privados.
3. HTTP: registre método, rota, status e corpo relevante; status isolado não prova sucesso.
4. Banco: registre consulta, contagem e invariantes; nunca exporte dados sensíveis para evidência pública.
5. UI: registre fluxo, viewport, console/rede e screenshot permitido; não capture telas protegidas.
6. Build/test: registre comando, versão, exit code e resumo real; não invente testes não executados.
7. Para artefatos importantes, use SHA-256 e registre tamanho e origem.
8. Para publicação, registre commit SHA local e remoto, visibilidade, branch e arquivos publicados.
9. Use logs estruturados e correlação por task/session ID quando disponível; não armazene conteúdo secreto.
10. Retenção e acesso devem ser proporcionais ao risco e às políticas do ambiente.

## Estados de evidência
- **PROVADO:** observação direta, repetível e ligada ao requisito.
- **INDICATIVO:** sinal útil, mas não prova o resultado completo.
- **AUSENTE:** não coletado ou ferramenta indisponível.
- **CONTRADITÓRIO:** fontes divergem; não concluir até reconciliar.

## Exemplo
```text
TESTE: API de criação
COMANDO: curl.exe -sS -D headers.txt -o body.json -w "%{http_code}" -X POST ...
EXIT_CODE: 0
HTTP: 201
CORPO: {"id":"fixture-123","status":"created"}
PERSISTÊNCIA: GET /items/fixture-123 -> 200, status=created
RESULTADO: PROVADO
```
