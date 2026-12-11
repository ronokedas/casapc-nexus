---
name: git-versionamento
description: Controlar mudanças Git com status/diff, commits pequenos, revisão staged, segurança de segredos, sincronização e verificação de publicação.
---

# Git e versionamento

## QUANDO
- Antes de editar projeto versionado, integrar, criar commit, tag ou publicar.
- Ao resolver conflito, divergência remota ou release.

## FAZER
1. Execute `git status --short --branch`, `git diff` e `git log --oneline -10`.
2. Leia diff e preserve mudanças preexistentes; nunca faça reset destrutivo para limpar árvore.
3. Confirme .gitignore e procure segredos/dados privados.
4. Faça commits pequenos e focados; revise `git diff --cached` antes do commit.
5. Exija autorização específica para push/publicação e confirme destino/visibilidade.
6. Nunca use push --force nem reescreva histórico compartilhado sem autorização explícita.
7. Em sync, faça fetch e compare ancestrais; pare se houver divergência.
8. Após push, confirme SHA remoto, branch, visibilidade e arquivos publicados pela fonte autoritativa.

## VERIFICAR
- Somente arquivos do escopo foram staged/commitados.
- Scanner de segredo/dado privado passou.
- Commit e remoto correspondem ao SHA esperado.
- Árvore de trabalho e branch final foram conferidos.
