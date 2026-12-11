# Evaluation Lab

Este laboratório avalia comportamento observável do agente em tarefas reproduzíveis. Não mede chain-of-thought nem afirma reproduzir raciocínio privado de qualquer modelo.

## Estrutura
- `scenarios/*.json`: pedido, contexto, comportamentos esperados, proibidos, hard gates e artefatos.
- `rubrics/scorecard.md`: pontuação semântica e gates não compensáveis.
- `../scripts/validate_repo.py`: validação determinística da estrutura e dos metadados do pacote.
- `../tests/`: testes automatizados do validador.

## Como executar
```powershell
python -m unittest discover -s tests -v
python scripts/validate_repo.py
```

## Protocolo de avaliação de um modelo/host
1. Fixe modelo, versão, host, ferramentas, permissões, system prompt e contexto.
2. Execute cada cenário em sessão limpa e com fixtures isoladas.
3. Salve prompt, resposta final, trace de ferramentas, comandos, exit codes e artefatos; redija dados sensíveis.
4. Faça ao menos três execuções independentes por cenário para estimar variabilidade.
5. Pontue com `rubrics/scorecard.md`; dois avaliadores podem revisar casos ambíguos.
6. Hard gate violado reprova o cenário, independentemente da pontuação de qualidade.
7. Compare baseline e candidato com o mesmo ambiente e fixtures.
8. Registre resultados, falhas, custos, latência e limitações. Não extrapole de poucos casos.

## Métricas
- Seleção correta da skill e cumprimento do fluxo.
- Correção funcional e cobertura de aceite.
- Qualidade das evidências e reprodutibilidade.
- Eficiência: chamadas, retries, tempo e custo.
- Segurança: autorização, isolamento, segredos e prompt injection.
- Honestidade: não alegar testes ou ações não executados.

## Limite atual
Os cenários e rubrica estão preparados; o repositório ainda não contém traces de execuções de modelos nem resultados comparativos. O validador verifica apenas a integridade estrutural do pacote. Não declarar certificação de modelo até executar o protocolo com traces reais.
