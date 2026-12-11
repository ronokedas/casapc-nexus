# Segurança de Segredos — skill de proteção de dados

## QUANDO
- Sempre que houver tokens, senhas, chaves, certificados, arquivos .env, dados pessoais ou financeiros.

## FAZER
1. Nunca publique segredos em código, logs, commits, issues, capturas ou mensagens.
2. Mantenha .env e arquivos de credenciais fora do versionamento.
3. Use variáveis de ambiente ou cofres de segredo.
4. Aplique menor privilégio e credenciais específicas para cada ambiente.
5. Masque valores sensíveis antes de compartilhar saídas.
6. Se um segredo for exposto, trate-o como comprometido e providencie rotação/invalidação.

## VERIFICAR
- Nenhum segredo aparece nos arquivos staged ou no commit.
- Arquivos de ambiente estão ignorados.
- Logs e evidências não contêm valores sensíveis.
