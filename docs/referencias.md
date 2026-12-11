# Referências técnicas

Referências consultadas em 11/12/2026. São bases para evolução do protocolo, não certificações nem garantias de segurança. Verifique sempre a versão vigente antes de adotar controles normativos.

## Segurança agentic
- **OWASP Top 10 for Agentic Applications 2026:** https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
  Base para goal hijacking, tool misuse, identity/privilege abuse, supply chain, code execution, memory poisoning, inter-agent communication, cascading failures, human-agent trust e rogue agents.
- **OWASP Agentic Skills Top 10:** https://owasp.github.io/www-project-agentic-skills-top-10/
  Riscos específicos da camada de skills: origem, permissões, instalação, dependências, execução e governança.

## Desenvolvimento e cadeia de suprimentos
- **NIST Secure Software Development Framework (SSDF), SP 800-218:** https://csrc.nist.gov/projects/ssdf
  Práticas de preparação, proteção do software, produção segura e resposta a vulnerabilidades.
- **SLSA Specification:** https://slsa.dev/spec/v1.0/
  Proveniência e integridade da cadeia de build; aplicar níveis conforme maturidade e criticidade.
- **GitHub Actions — secure use:** https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions
  Permissões mínimas, revisão de actions e fixação por SHA imutável.

## Evals e observabilidade
- **OpenAI — Testing Agent Skills Systematically with Evals (22 Jan 2026):** https://developers.openai.com/blog/eval-skills
  Define avaliação como prompt, trace/artefatos, checks determinísticos e rubrica; recomenda medir acionamento da skill, comandos, resultados e eficiência.
- **OpenTelemetry GenAI semantic conventions:** https://opentelemetry.io/docs/specs/semconv/gen-ai/
  Convenções para traces e métricas de operações GenAI; adotar somente quando compatível com a política de privacidade e retenção.

## Como usar
1. Relacione cada controle a uma ameaça, requisito ou risco concreto.
2. Registre a versão/data da referência quando ela influenciar uma decisão.
3. Não copie controles sem avaliar contexto, custo e aplicabilidade.
4. Prefira padrões oficiais e fontes primárias; discussão comunitária serve como sinal, não como autoridade normativa.
