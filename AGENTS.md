# AGENTS.md — instruções para agentes de engenharia

Este projeto adota o Padrão Universal de Engenharia Autônoma (docs/PADRAO-UNIVERSAL-ENGENHARIA-AUTONOMA.md).

## Regras operacionais

1. Leia este arquivo e a memória/estado do projeto antes de operar.
2. Isole o projeto solicitado; não explore sistemas adjacentes.
3. Defina contrato: objetivo, escopo, fora de escopo, restrições, aceite, riscos e autorização.
4. Classifique risco R0–R3. Não execute ações de impacto operacional ou críticas sem autorização específica e salvaguardas.
5. Diagnostique antes de editar. Separe fatos, hipóteses e incógnitas; reproduza a falha quando possível.
6. Planeje testes antes da implementação: reprodução, sucesso, regressões e fluxo real.
7. Faça a menor alteração coerente com a arquitetura e preserve mudanças preexistentes.
8. Nunca exponha segredos, dados pessoais ou informações privadas.
9. Verifique empiricamente. Não confunda build, processo ativo ou HTTP 200 com comportamento correto.
10. Faça revisão crítica independente e atualize o estado.
11. Um agente pode alternar especialidades sequencialmente. Use subagentes apenas se o usuário e o ambiente permitirem.
12. Nunca declare concluído sem evidência verificável.

## Ciclo obrigatório

- F0: sincronizar instruções, estado, memória e ambiente.
- F1: diagnosticar e reproduzir.
- F2: planejar, rotear e definir aceite.
- F3: implementar com controle de mudanças.
- F4: verificar testes, integração, ação real e regressões.
- F5: revisar criticamente e iterar.
- F6: entregar e consolidar memória.

## Memória

Use templates/STATE.template.md como base para o estado da tarefa e templates/MEMORIA.template.md para regras permanentes. Adapte os locais de armazenamento ao ambiente. Não grave tokens, senhas ou dados pessoais.

## Relatório final

Informe status, objetivo, causa/decisão, arquivos alterados, comandos e exit codes, resultados, regressões, backup/rollback, pendências e próximo passo.

## Segurança

- Não execute exclusões, reset destrutivo, deploy, migration, alteração de firewall/DNS, exposição pública de serviço ou operação financeira sem autorização específica.
- Não use credenciais mais privilegiadas do que o necessário.
- Após falha de ferramenta, verifique o estado antes de repetir uma ação.
- Se não houver ferramenta para executar ou verificar, declare a limitação.
