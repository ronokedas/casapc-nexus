---
name: recuperacao-falhas
description: Recuperar operações interrompidas, MCP desconectado, timeout, escrita parcial, retries e rollback sem duplicar efeitos. Use quando o resultado de uma ação for incerto.
---

# Recuperação de falhas e idempotência

## QUANDO
- Timeout ou desconexão durante uma operação.
- Resultado parcial/desconhecido, retry, duplicação, compensação ou rollback.
- Serviço ou fluxo precisa retomar de checkpoint.

## FAZER
1. Suspenda novas escritas dependentes.
2. Consulte `docs/recuperacao-e-idempotencia.md`.
3. Reconcilie o estado no sistema autoritativo antes de repetir.
4. Classifique: NAO_INICIADA, EM_ANDAMENTO, CONCLUIDA, FALHOU_SEM_EFEITO, PARCIAL ou DESCONHECIDA.
5. Use chave idempotente estável; não crie uma nova para a mesma intenção.
6. Defina limite de tentativas, backoff e orçamento.
7. Para parcialidade, calcule diferença e aplique compensação autorizada.
8. Atualize checkpoint com último efeito confirmado e próximo passo seguro.

## VERIFICAR
- Estado final foi confirmado por fonte autoritativa.
- Retry não duplicou o efeito.
- Compensação/rollback foi testado ou limitação declarada.
- Nenhuma ação R2/R3 ocorreu sem autorização específica.
