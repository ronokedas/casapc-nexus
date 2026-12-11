# Matriz de autorização e risco

A classificação define salvaguardas; não concede permissão. Políticas do ambiente e leis aplicáveis prevalecem.

## Níveis

| Nível | Exemplos | Padrão |
|---|---|---|
| R0 — leitura | listar, ler, pesquisar, logs, status, consultas read-only | permitido dentro do escopo e permissões existentes |
| R1 — reversível | editar arquivo local, criar teste, gerar artefato descartável, branch local | executar se escopo claro; backup/diff quando apropriado |
| R2 — impacto operacional/externo | restart, migration, alterar config compartilhada, deploy, commit/push, criar recurso externo, enviar mensagem, mudar DNS/firewall | exigir aprovação explícita para ação, alvo e escopo; plano, backup/rollback e verificação |
| R3 — crítico/irreversível | apagar dados/volumes, reset destrutivo, expor credencial, ordem financeira real, movimentar dinheiro, ação legalmente vinculante | aprovação explícita e específica imediatamente antes; salvaguardas reforçadas; nunca inferir autorização |

## Gates por ação

| Ação | Gate mínimo |
|---|---|
| Editar código local | R1; escopo e rollback identificados |
| Criar commit local | aprovação do escopo de commit quando não estiver previamente autorizado |
| Push/publicação pública | aprovação explícita do destino, conteúdo e visibilidade; scan de segredos/dados privados; revisão do diff staged |
| Deploy/restart/migration | aprovação do ambiente/serviço; backup restaurável; plano de rollback; janela e healthcheck |
| Alterar rede, proxy, DNS, firewall ou porta pública | aprovação explícita da mudança e do alvo; registrar estado anterior e restauração |
| Apagar arquivo, volume, banco ou histórico | R3; listar alvo e impacto; backup/restore validado; confirmação específica |
| Acessar/usar credenciais | somente credencial fornecida/conectada e escopo mínimo; nunca imprimir ou copiar para logs |
| Enviar comunicação externa | mostrar destinatário, conteúdo e canal; confirmação antes de enviar |
| Ação financeira/ordem real | nunca inferir; confirmação explícita por ação, instrumento, quantidade, preço e conta; simulação por padrão |

## Forma válida de autorização

A autorização deve identificar:
1. **Ação:** o que será feito.
2. **Alvo:** arquivo, repositório, ambiente, serviço, conta ou destinatário.
3. **Escopo:** conteúdo/recursos abrangidos e exclusões.
4. **Limite:** quantidade, custo, janela ou efeito máximo, quando aplicável.

"Pode resolver", "aprovado" ou autorização antiga não liberam automaticamente uma ação de risco diferente. Uma aprovação de plano cobre somente as ações nele descritas. Mudança material de alvo, efeito ou risco exige nova aprovação.

## Regras de parada
- Se o executor não consegue provar o alvo ou o estado, não execute.
- Se backup ou rollback não puder ser validado, não prossiga com ação que dependa dele.
- Se uma ferramenta retornar timeout após possível escrita, classifique resultado como DESCONHECIDO e reconcilie o estado.
- Nunca contorne um gate com outra ferramenta, identidade ou caminho indireto.
- Registre aprovação, executor, escopo e resultado sem guardar segredos.
