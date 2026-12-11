# Contributing

Contributions are welcome when they improve clarity, safety, reproducibility or measurable behavior.

## Before opening a change
1. Read `AGENTS.md`, the universal protocol and the relevant skill.
2. Explain the problem, scope, threat/risk implications and acceptance criteria.
3. Keep changes focused; do not include private project files, credentials, personal data, private logs or machine-specific configuration.
4. Add or update an eval scenario for a new behavior or a regression that should not recur.
5. Add deterministic tests when a property can be checked without a model.
6. Update documentation, skill index and version notes when behavior or routing changes.

## Required local checks
```powershell
python -m unittest discover -s tests -v
python scripts/validate_repo.py
git diff --check
```

Describe tests actually executed, exact results and any limitations. Do not claim that an agent/model benchmark passed unless traces from real runs were captured and scored.

## Security-sensitive changes
- Review `docs/modelo-de-ameacas.md` and `docs/matriz-de-autorizacao.md`.
- Never weaken hard gates to improve a benchmark score.
- Pin GitHub Actions by full commit SHA and explain the reviewed release.
- Never include secrets in fixtures; use synthetic placeholders.
- Do not add external writes or credentials to CI.

By submitting a contribution, you agree that it may be distributed under this repository's MIT License.
