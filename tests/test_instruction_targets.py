"""Offline regression tests; never scan the real user's home."""
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('scanner', ROOT / 'scripts/scan_instructions.py')
scanner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scanner)


class TargetsTest(unittest.TestCase):
    def test_default_home_targets(self):
        paths = [
            '.claude/CLAUDE.md', '.codex/AGENTS.md', '.codex/AGENTS.override.md',
            'Documents/한글 project/CLAUDE.md', 'Documents/other/AGENTS.md',
            'Documents/dev/demo/CLAUDE.md', 'Documents/dev/demo/AGENTS.md',
            '.claude/skills/example/SKILL.md', '.codex/skills/example/SKILL.md',
            '.claude/plugins/cache/market/plugin/1.0/skills/example/SKILL.md',
            '.codex/plugins/cache/market/plugin/1.0/skills/example/SKILL.md',
        ]
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp).resolve()
            for relative in paths:
                p = home / relative
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text('Fixture instructions only.', encoding='utf-8')
            # MCP/credential contents should not be needed for these targets.
            secret = home / '.claude/plugins/cache/market/plugin/1.0/settings.json'
            secret.write_text('{}', encoding='utf-8')
            config = json.loads((ROOT / 'data/instruction_targets.json').read_text(encoding='utf-8'))
            config['targets'] = [t for t in config['targets'] if t['path'].startswith('~')]
            config['globs'] = [g for g in config['globs'] if g['pattern'].startswith('~')]
            with patch.dict(os.environ, {'HOME': str(home), 'USERPROFILE': str(home)}):
                found = [p for _, p, _ in scanner.unique_paths(config)]
            self.assertEqual(set(found), {home / p for p in paths})
            self.assertEqual(len(found), len(set(found)))

    def test_antigravity_optional_targets_do_not_add_partial_issues(self):
        existing = [
            '.gemini/GEMINI.md',
            '.gemini/config/rules/style.md',
            '.gemini/config/plugins/gmail/skills/gmail/SKILL.md',
            'dev/demo/GEMINI.md',
            'dev/demo/.agents/AGENTS.md',
            'dev/demo/.agents/rules/testing.md',
            'dev/demo/.agent/rules/legacy.md',
            'dev/demo/.agents/skills/helper/SKILL.md',
            'dev/demo/.agent/skills/legacy-helper/SKILL.md',
            'Documents/demo/GEMINI.md',
            'Documents/demo/.agents/rules/doc-rule.md',
            'Documents/dev/demo/.agents/GEMINI.md',
            'Documents/dev/demo/.agent/skills/doc-skill/SKILL.md',
        ]
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp).resolve()
            for relative in existing:
                p = home / relative
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text('Fixture Antigravity rule.', encoding='utf-8')
            config = json.loads((ROOT / 'data/instruction_targets.json').read_text(encoding='utf-8'))
            agy_globs = [g for g in config['globs']
                         if any(k in g['pattern'] for k in ('.gemini', 'GEMINI.md', '.agents/', '.agent/'))]
            scoped = {'targets': [], 'globs': agy_globs}
            with patch.dict(os.environ, {'HOME': str(home), 'USERPROFILE': str(home)}):
                found, issues, _, _ = scanner.collect_paths(scoped)
            self.assertEqual(issues, [])
            self.assertCountEqual([p for _, p, _ in found], [home / p for p in existing])
            scopes = {p.relative_to(home).as_posix(): s for s, p, _ in found}
            self.assertEqual(scopes['.gemini/GEMINI.md'], 'global')
            self.assertEqual(scopes['.gemini/config/rules/style.md'], 'global')
            self.assertEqual(scopes['.gemini/config/plugins/gmail/skills/gmail/SKILL.md'], 'skill')
            self.assertEqual(scopes['dev/demo/.agents/rules/testing.md'], 'project')
            self.assertEqual(scopes['dev/demo/.agent/rules/legacy.md'], 'project')
            self.assertEqual(scopes['dev/demo/.agents/skills/helper/SKILL.md'], 'skill')
            self.assertEqual(scopes['dev/demo/.agent/skills/legacy-helper/SKILL.md'], 'skill')
            self.assertEqual(scopes['Documents/demo/.agents/rules/doc-rule.md'], 'project')
            self.assertEqual(scopes['Documents/dev/demo/.agent/skills/doc-skill/SKILL.md'], 'skill')


if __name__ == '__main__':
    unittest.main()
