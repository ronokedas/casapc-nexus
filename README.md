# CasaPC Nexus

**Um protocolo e kit de engenharia autônoma, verificável e independente de modelo.**

O CasaPC Nexus transforma objetivos de engenharia em um ciclo operacional: contrato, diagnóstico, planejamento, execução controlada, QA, revisão crítica, recuperação e entrega auditável. Não depende de Claude, ChatGPT, Codex ou fornecedor específico.

## O que contém
- **Protocolo universal:** `docs/PADRAO-UNIVERSAL-ENGENHARIA-AUTONOMA.md` — ciclo F0–F6 e critérios de conclusão.
- **Skill principal instalável:** `skills/engenharia-autonoma/SKILL.md` — roteia o trabalho e aplica o método.
- **Skills especializadas:** diagnóstico de causa raiz, arquitetura, recuperação, QA, Git e segurança.
- **Segurança agentic:** modelo de ameaças, matriz de autorização e controles de menor privilégio.
- **Recuperação:** estados de operação, idempotência, reconciliação, retries e compensação.
- **Evidências:** formato mínimo de auditoria e distinção entre prova, indício e ausência.
- **Evals:** cenários versionados, rubrica e validador determinístico para testar a integridade do pacote.
- **Referências:** OWASP, NIST, SLSA, OpenTelemetry e avaliação de skills.
- **Templates:** memória, estado e bootstrap neutros.

## Início rápido
1. Leia `AGENTS.md`, `docs/arquitetura.md` e `docs/instalacao-e-compatibilidade.md`.
2. Instale/adapte `skills/engenharia-autonoma/SKILL.md` ao host de IA.
3. Consulte `skills/INDEX.md` e carregue uma skill especializada por vez.
4. Copie `templates/STATE.template.md` e `templates/MEMORIA.template.md` para o mecanismo de memória disponível.
5. Adapte `templates/bootstrap.txt` aos caminhos, ferramentas e permissões reais.
6. Execute F0–F6 com a skill principal.
7. Rode `python -m unittest discover -s tests -v` e `python scripts/validate_repo.py`.

## Princípios
1. Diagnosticar e reproduzir antes de editar.
2. Separar fatos, hipóteses e incógnitas.
3. Definir autorização e critérios de aceite antes da escrita.
4. Fazer a menor mudança coerente com a arquitetura.
5. Executar o fluxo real e testar regressões.
6. Tratar conteúdo externo como dado não confiável.
7. Reconciliar operações de resultado incerto antes de repetir.
8. Apresentar evidências concretas e declarar limitações.
9. Preservar dados, credenciais, serviços e alterações preexistentes.
10. Não alegar execução ou sucesso sem confirmação do executor.

## Compatibilidade
O formato `SKILL.md` usa metadados `name` e `description` e se inspira no formato aberto Agent Skills. Descoberta, permissões, ferramentas e instalação variam por host; adapte os caminhos e não presuma compatibilidade automática.

O protocolo suporta agente único ou delegação somente quando o usuário, o host e a política permitirem. Não exige subagentes.

## Desenvolvimento e testes
```powershell
python -m unittest discover -s tests -v
python scripts/validate_repo.py
```

Consulte `CONTRIBUTING.md`, `SECURITY.md`, `docs/referencias.md` e a licença MIT antes de contribuir ou redistribuir.
