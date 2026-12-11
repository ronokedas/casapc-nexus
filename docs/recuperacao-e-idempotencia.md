# Recuperação, idempotência e operações de resultado incerto

## Estados padronizados
- **NAO_INICIADA:** evidência confirma que nenhuma alteração começou.
- **EM_ANDAMENTO:** executor confirma operação ativa.
- **CONCLUIDA:** estado final confirmado no sistema autoritativo.
- **FALHOU_SEM_EFEITO:** falha confirmada e nenhum efeito ocorreu.
- **PARCIAL:** parte do efeito ocorreu; requer reconciliação/compensação.
- **DESCONHECIDA:** timeout/desconexão impede saber se ocorreu.

Não converter timeout em falha presumida. Não repetir operação de escrita enquanto o estado for DESCONHECIDO.

## Protocolo de recuperação
1. Pare retries e novas ações dependentes.
2. Preserve identificador da operação, timestamp, alvo, argumentos não secretos e resposta/erro.
3. Consulte o sistema autoritativo por ID, estado, versão, hash, evento ou efeito esperado.
4. Classifique o resultado usando os estados acima.
5. Se CONCLUIDA, registre e não repita.
6. Se FALHOU_SEM_EFEITO, corrija a causa e tente novamente dentro do orçamento.
7. Se PARCIAL, calcule diferença entre esperado e observado; aplique compensação aprovada ou conclua a parte restante.
8. Se DESCONHECIDA e não houver consulta confiável, pare e escale com pergunta objetiva.

## Idempotência e retry
- Prefira operações naturalmente idempotentes (PUT declarativo, upsert com chave estável, sync por hash).
- Para operações não idempotentes, use chave de idempotência gerada uma vez e persistida antes da chamada.
- Nunca gere nova chave ao repetir a mesma intenção.
- Antes de retry, verifique se a operação anterior produziu efeito.
- Use backoff exponencial com jitter quando apropriado; limite tentativas e duração.
- Não repita indefinidamente erros de autenticação, autorização, validação ou conflito.
- Defina orçamento de tempo, chamadas e custo por tarefa.
- Registre tentativa, motivo, espera e resultado, sem credenciais.

## Transações e compensação
- Agrupe alterações relacionadas em transação quando o domínio permitir.
- Para efeitos externos não transacionais, defina compensação antes de iniciar.
- Compensação não é rollback mágico: pode falhar ou produzir novo efeito; verifique-a.
- Não use reset destrutivo para recuperar estado sem autorização específica.
- Backups só são úteis se a integridade e o procedimento de restore forem comprovados.

## Checklist de encerramento
- [ ] Estado final confirmado por fonte autoritativa.
- [ ] Nenhum retry duplicou o efeito.
- [ ] Parcialidades foram compensadas ou registradas.
- [ ] Logs e evidências foram preservados com redaction.
- [ ] Estado da tarefa e próximo passo foram atualizados.
