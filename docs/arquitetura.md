# Arquitetura do CasaPC Nexus

## Camadas
1. **Protocolo universal:** contrato, risco, ciclo F0–F6, critérios de conclusão e relatório; independente de fornecedor.
2. **Skill principal:** interpreta a tarefa, escolhe perfil, coordena o ciclo e roteia especialidades.
3. **Skills especializadas:** capacidades pequenas com gatilho, procedimento e verificação próprios.
4. **Adaptadores de ambiente:** instruções de host, ferramentas, permissões, memória e particularidades de execução.
5. **Scripts verificadores:** validações determinísticas que não dependem de julgamento do modelo.
6. **Evals:** cenários controlados para medir acionamento, comportamento, segurança e qualidade.
7. **Evidências e memória:** estado da tarefa, trilha de execução e aprendizado reutilizável.

## Fluxo

```mermaid
flowchart TD
  A[Pedido e contexto] --> B[Contrato e risco]
  B --> C[Sincronizar e diagnosticar]
  C --> D[Plano e testes]
  D --> E[Skill especializada]
  E --> F[Execução controlada]
  F --> G[QA e revisão crítica]
  G --> H{Aceite provado?}
  H -- Não --> C
  H -- Sim --> I[Estado e entrega]
  I --> J[Aprendizado validado]
```

## Limites arquiteturais
- Núcleo universal não deve conter caminhos, nomes de usuário, credenciais, IDs de máquina ou dependências de um único fornecedor.
- Adaptações específicas ficam em diretórios separados e podem substituir ferramentas indisponíveis sem alterar os princípios.
- Skills não duplicam responsabilidade; a principal roteia, a especializada executa uma capacidade delimitada.
- Scripts automatizam verificações objetivas; não tentam decidir semântica de negócio.
- Evals medem resultados observáveis, não alegam medir raciocínio privado.
- Um ambiente pode exigir agente único. Delegação nunca é requisito do protocolo.

## Decisões
- Manter F0–F6 como espinha dorsal.
- Classificar risco e autorização separadamente: nível de risco não concede permissão.
- Tratar resultado incerto como estado próprio, não como falha automática.
- Usar gates determinísticos para segurança e integridade; rubricas para qualidade semântica.
- Compatibilidade de instalação é responsabilidade do adaptador/host, não uma promessa universal de execução.
