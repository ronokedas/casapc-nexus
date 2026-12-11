# Git Versionamento — skill de controle de mudanças

## QUANDO
- Antes de editar um projeto versionado.
- Antes de publicar ou integrar alterações.

## FAZER
1. Execute git status, git diff e git log --oneline -10.
2. Leia o diff completo e preserve alterações fora do escopo.
3. Confirme que arquivos de segredo e dados locais estão ignorados.
4. Faça commits pequenos, com mensagens que descrevam a mudança.
5. Revise git diff --cached antes do commit.
6. Não use push --force nem reescreva histórico compartilhado sem autorização.
7. Em deploy, prefira fast-forward e pare se houver divergência.

## VERIFICAR
- Apenas arquivos previstos foram incluídos.
- Nenhum segredo foi commitado.
- git status e git log --oneline -3 conferidos após o commit.
