---
name: qa-auditor
description: Gate de qualidade após qualquer alteração. Executa testes, ação real, regressões, persistência, segurança e registra evidências antes da conclusão ou publicação.
---

# QA Auditor — verificação empírica

## QUANDO
- Após alterações de código, configuração, banco, API ou interface.
- Antes de concluir, integrar, criar release ou publicar.

## FAZER
1. Converta critérios de aceite em checks observáveis.
2. Rode sintaxe, lint, typecheck, build e testes aplicáveis.
3. Execute unitários, integração, contrato, E2E e regressões relevantes.
4. Execute o fluxo principal real; verifique persistência e estados de erro/vazio.
5. Verifique permissões, limites, timeout, concorrência e recuperação conforme risco.
6. Revise logs, console e rede; HTTP status e corpo são obrigatórios.
7. Para UI, valide teclado, foco, responsividade, acessibilidade e viewports relevantes.
8. Para releases, verifique diff, arquivos staged, segredos, dependências e proveniência aplicável.
9. Registre comando/ação, executor, versão, exit code, saída, artefato e limitações.
10. Não transforme teste não executado em aprovação; corrija falhas antes de concluir.

## VERIFICAR
- Critérios de aceite têm evidência PROVADO ou limitação explícita.
- Fluxo principal e regressões passaram.
- Sem erros relevantes novos em logs/console/rede.
- Persistência, segurança e rollback foram avaliados.
- Evidências estão redigidas e reproduzíveis.
