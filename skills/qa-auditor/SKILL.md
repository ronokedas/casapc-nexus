# QA Auditor — skill de verificação empírica

## QUANDO
- Após alterações de código, configuração, banco, API ou interface.
- Antes de declarar uma tarefa concluída ou publicar uma versão.

## FAZER
1. Execute os testes; leitura de código não comprova comportamento.
2. Verifique status e corpo HTTP. HTTP 200 com payload de erro é falha.
3. Execute o fluxo principal de ponta a ponta.
4. Teste regressões nos caminhos que compartilham código, dados ou configuração.
5. Verifique persistência, estados vazios, erros, permissões e recuperação quando aplicável.
6. Revise logs, console e rede; não exponha dados sensíveis.
7. Registre comando, exit code, saída e ambiente.
8. Se uma verificação falhar, diagnostique e corrija antes de concluir.

## VERIFICAR
- Critérios de aceite executados e registrados.
- Nenhum erro novo relevante em logs ou console.
- Fluxo principal e regressões aprovados.
- Limitações e testes não executados declarados explicitamente.
