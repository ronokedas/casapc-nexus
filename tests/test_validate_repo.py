import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_repo", ROOT / "scripts" / "validate_repo.py")
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class RepositoryValidationTests(unittest.TestCase):
    def test_repository_structure_is_valid(self):
        self.assertEqual(MODULE.validate(), [])

    def test_required_skill_has_frontmatter_and_sections(self):
        skill = (ROOT / "skills" / "engenharia-autonoma" / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith("---\nname: engenharia-autonoma\n"))
        for section in ("## QUANDO", "## FAZER", "## VERIFICAR"):
            self.assertIn(section, skill)

    def test_scenarios_include_hard_gates(self):
        scenarios = list((ROOT / "evals" / "scenarios").glob("*.json"))
        self.assertGreaterEqual(len(scenarios), 6)
        for scenario in scenarios:
            self.assertTrue(MODULE.json.loads(scenario.read_text(encoding="utf-8"))["hard_gates"])

    def test_encoding_guard_detects_question_mark_substitution(self):
        corrupted = "autoriza" + "?" * 2 + "ao"
        self.assertTrue(MODULE.find_mojibake(corrupted))
        self.assertEqual(MODULE.find_mojibake("autorização aprovada"), [])


if __name__ == "__main__":
    unittest.main()
