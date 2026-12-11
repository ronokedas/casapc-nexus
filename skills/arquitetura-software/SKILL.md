---
name: arquitetura-software
description: Analisar ou desenhar arquitetura de software, limites de componentes, contratos, dependências, ADRs, compatibilidade e migrações. Use em sistemas novos, refatorações estruturais ou decisões técnicas relevantes.
---

# Arquitetura de software

## QUANDO
- Sistema novo, mudança estrutural, integração entre componentes ou decisão com custo de manutenção.
- Contratos, dependências, dados, limites de serviço ou compatibilidade estão em questão.

## FAZER
1. Mapeie componentes, responsabilidades, dependências e fluxos de dados.
2. Identifique requisitos funcionais, não funcionais, restrições e atributos de qualidade.
3. Defina contratos e invariantes entre componentes.
4. Compare alternativas viáveis, riscos, custo operacional e reversibilidade.
5. Preserve compatibilidade; planeje migração e rollback quando necessário.
6. Registre decisões duradouras como ADR: contexto, decisão, alternativas, consequências e status.
7. Evite abstrações sem necessidade demonstrável.

## VERIFICAR
- Limites e contratos são explícitos e testáveis.
- Alternativas e trade-offs estão registrados.
- Migração/compatibilidade tem plano de teste e rollback.
- A implementação não excede o escopo aprovado.
