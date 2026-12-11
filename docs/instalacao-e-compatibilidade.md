# Instalação e compatibilidade entre hosts

## O que é portátil
- O protocolo universal em `docs/PADRAO-UNIVERSAL-ENGENHARIA-AUTONOMA.md`.
- Skills em Markdown com frontmatter `name` e `description`.
- Cenários JSON, rubricas e verificadores Python sem dependências externas.
- Templates de estado, memória e bootstrap.

## O que depende do host
- Diretório onde skills são descobertas e carregadas.
- Sintaxe de metadados, manifests adicionais e mecanismos de ativação.
- Ferramentas disponíveis, schemas, permissões, sandbox, rede e execução.
- Persistência de memória, estado e traces.
- Regras de aprovação, confirmação e delegação.

## Procedimento de adaptação
1. Leia a documentação oficial do host e confirme sua versão.
2. Mapeie a pasta de skills, formato de metadados e política de descoberta.
3. Instale primeiro somente a skill principal e as referências necessárias.
4. Configure um adaptador local com caminhos, ferramentas e permissões reais; não edite o núcleo universal para inserir dados pessoais.
5. Configure memória persistente usando os templates e política de retenção do host.
6. Execute os cenários aplicáveis de `evals/` em ambiente descartável.
7. Teste permissões reais, inclusive negação de ações fora do escopo.
8. Documente versão do host, data, ferramentas, limitações e resultados.
9. Só então amplie para skills especializadas.

## Perfis de host
- **Codex / Agent Skills:** confirme o mecanismo de descoberta de skills e o formato suportado na versão instalada; frontmatter é a entrada base deste pacote, não garantia de instalação automática.
- **Claude Code:** adapte instruções e local de skills à documentação vigente; preserve o ciclo e gates sem presumir equivalência de ferramentas.
- **ChatGPT / Work / MCP:** use o conteúdo como protocolo de operação; as ferramentas conectadas e ações disponíveis dependem do produto, plano, plugins e permissões.
- **Modelos locais / outros agentes:** crie adaptador explícito para filesystem, shell, navegador, memória e autorização; declare quando uma capacidade não existe.

## Atualização e rollback
- Atualize primeiro em cópia/branch de teste.
- Revise diff, metadados, permissões e dependências.
- Rode testes estruturais e evals do host.
- Preserve a versão anterior e o hash para rollback.
- Não sincronize automaticamente configurações, memória ou credenciais entre hosts.
