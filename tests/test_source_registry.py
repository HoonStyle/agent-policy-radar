import json
from pathlib import Path
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


class RegistryTests(unittest.TestCase):
    def test_unique_official_sources(self):
        sources = json.loads((ROOT / 'data/source_registry.json').read_text(encoding='utf-8'))['sources']
        self.assertEqual(len(sources), len({s['id'] for s in sources}))
        self.assertEqual(len(sources), len({s['url'] for s in sources}))
        hosts = {'platform.claude.com', 'code.claude.com', 'developers.openai.com',
                 'cookbook.openai.com', 'learn.chatgpt.com', 'modelcontextprotocol.io',
                 'docs.typesafe.ai', 'agentskills.io', 'antigravity.google'}
        for source in sources:
            url = urlsplit(source['url'])
            self.assertEqual(url.scheme, 'https')
            self.assertIn(url.hostname, hosts)
            self.assertTrue(source['label'])

    def test_current_guidance_and_historical_label(self):
        sources = {s['id']: s for s in json.loads((ROOT / 'data/source_registry.json').read_text(encoding='utf-8'))['sources']}
        required = {'anthropic-release-notes', 'claude-opus55-prompting', 'claude-opus55-migration',
                    'openai-release-notes', 'openai-latest-model', 'openai-gpt6-sol',
                    'openai-gpt6-luna', 'openai-gpt61-sol', 'openai-codex-models'}
        self.assertTrue(required <= sources.keys())
        self.assertIn('Historical reference', sources['openai-gpt5-prompting-guide']['label'])

    def test_gpt62_gpt63_and_fable52_review_sources(self):
        sources = {s['id']: s for s in json.loads((ROOT / 'data/source_registry.json').read_text(encoding='utf-8'))['sources']}
        required = {'openai-gpt63-astra', 'openai-gpt62-astra', 'openai-gpt62-sol',
                    'claude-fable52-prompting', 'claude-fable52-migration'}
        self.assertTrue(required <= sources.keys())
        self.assertIn('verified 2026-12-17: GPT-6.3 Astra', sources['openai-latest-model']['label'])
        skill = ROOT / 'skills/agent-policy-radar/SKILL.md'
        reference = skill.parent / 'references/model-transitions.md'
        self.assertTrue(reference.is_file())
        self.assertIn('references/model-transitions.md', skill.read_text(encoding='utf-8'))
        for source_id in required:
            self.assertIn(sources[source_id]['url'], reference.read_text(encoding='utf-8'))

    def test_antigravity_sources(self):
        sources = {s['id']: s for s in json.loads((ROOT / 'data/source_registry.json').read_text(encoding='utf-8'))['sources']}
        required = {'antigravity-releases', 'antigravity-changelog', 'antigravity-models',
                    'antigravity-rules', 'antigravity-skills', 'antigravity-plugins'}
        self.assertTrue(required <= sources.keys())
        for source_id in required:
            self.assertEqual(urlsplit(sources[source_id]['url']).hostname, 'antigravity.google')

    def test_jev_contract_and_review_sources(self):
        sources = {s['id']: s for s in json.loads((ROOT / 'data/source_registry.json').read_text(encoding='utf-8'))['sources']}
        required = {'typesafe-jev-coding-agents', 'typesafe-jev-models', 'typesafe-state',
                    'typesafe-primitives', 'typesafe-confidence', 'typesafe-api',
                    'typesafe-agent-skill', 'typesafe-building-guide'}
        self.assertTrue(required <= sources.keys())
        for source_id in required:
            self.assertEqual(urlsplit(sources[source_id]['url']).hostname, 'docs.typesafe.ai')
