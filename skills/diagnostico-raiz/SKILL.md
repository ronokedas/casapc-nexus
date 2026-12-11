---
name: diagnostico-raiz
description: Diagnosticar falhas técnicas com reprodução, fingerprint, fatos versus hipóteses e prova causal. Use antes de corrigir erros, sintomas intermitentes ou comportamento inesperado.
---

# Diagnóstico de causa raiz

## QUANDO
- Erro, comportamento inesperado, falha intermitente ou divergência de dados.
- A causa ainda não está comprovada ou existem múltiplas camadas possíveis.

## FAZER
1. Defina sintoma observável e impacto.
2. Faça pre-flight e leia logs/código/configuração relevantes.
3. Reproduza com o menor caso seguro; capture comando, stdout, stderr e exit code.
4. Trace o fluxo entre entrada, validação, regra, dependência, persistência e saída.
5. Separe fatos, hipóteses e incógnitas.
6. Registre fingerprint estável e hipótese que possa ser refutada.
7. Planeje teste que falha antes e passa depois.
8. Não edite até haver evidência suficiente; se não reproduzir, declare o limite e amplie observação.

## VERIFICAR
- Causa explica os sintomas observados.
- Hipóteses alternativas foram consideradas.
- Teste reproduz o defeito e distingue a correção de um falso positivo.
- Evidência e fingerprint foram registradas.
