# CasaPC Nexus

**Um protocolo de engenharia autônoma, verificável e independente de modelo.**

CasaPC Nexus organiza agentes de IA para trabalhar em projetos de software com diagnóstico antes da edição, planejamento explícito, execução controlada, testes reais, revisão crítica e entrega auditável.

O núcleo metodológico não depende de Claude, ChatGPT, Codex ou de um fornecedor específico. Pode ser adaptado a qualquer IA que tenha acesso autorizado às ferramentas necessárias.

## O que este repositório oferece

- Padrão Universal de Engenharia Autônoma: docs/PADRAO-UNIVERSAL-ENGENHARIA-AUTONOMA.md.
- AGENTS.md: instruções de projeto para agentes compatíveis com arquivos de instrução.
- Bootstrap: templates/bootstrap.txt.
- Templates de memória: estado de tarefa e regras permanentes.
- Skills de referência: QA, versionamento e proteção de segredos.

## Princípios

1. Diagnosticar e reproduzir antes de editar.
2. Separar fatos, hipóteses e incógnitas.
3. Definir critérios de aceite e testes antes da correção.
4. Fazer a menor mudança coerente com a arquitetura.
5. Executar o fluxo real e testar regressões.
6. Revisar criticamente antes de declarar concluído.
7. Apresentar evidências concretas: comando, código de saída e resultado.
8. Preservar dados, credenciais, serviços e alterações preexistentes.
9. Registrar o estado para permitir retomada por outra IA.
10. Declarar limitações; nunca inventar execução ou sucesso.

## Início rápido

1. Leia AGENTS.md.
2. Copie templates/STATE.template.md e templates/MEMORIA.template.md para o mecanismo de memória do seu ambiente.
3. Adapte templates/bootstrap.txt ao diretório e às ferramentas disponíveis.
4. Para cada tarefa, defina objetivo, escopo, restrições, aceite, risco e autorização.
5. Execute o ciclo F0–F6 do documento principal.

## Adaptação

O repositório contém padrões e templates, não credenciais nem configurações específicas de uma máquina. Ajuste os caminhos, comandos, ferramentas, regras de foco e mecanismo de memória à sua plataforma. Não conceda permissões que o agente não possui.

## Licença

MIT. Consulte LICENSE.
