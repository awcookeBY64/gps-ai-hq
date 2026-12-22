#!/usr/bin/env python3
"""
test_scripts.py - Mailchimp Journey Builder skill

Stdlib-only test suite for the four scripts in this directory
(fill_signoff.py also needs Node and the contact and document style skills;
its tests skip when they are missing). Run
before editing any script to catch regressions.

Usage:
    python scripts/test_scripts.py
    python scripts/test_scripts.py -v

Exit code 0 = all tests pass. Non-zero = at least one failure.
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).parent
PROJECT_DIR = SCRIPTS_DIR.parent


def run_script(script_name, *args, input_data=None):
    """Run a script and return (returncode, stdout, stderr)."""
    cmd = [sys.executable, str(SCRIPTS_DIR / script_name), *args]
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        input=input_data,
        cwd=str(PROJECT_DIR),
    )
    return result.returncode, result.stdout, result.stderr


class TestValidatePrerequisites(unittest.TestCase):
    """validate_prerequisites.py - journey config validation"""

    def test_template_prints_valid_json(self):
        rc, out, err = run_script('validate_prerequisites.py', '--template')
        self.assertEqual(rc, 0, f"--template should succeed; stderr: {err}")
        # Must be valid JSON
        data = json.loads(out)
        self.assertIn('journey_name', data)
        self.assertIn('trigger_tag', data)
        self.assertIn('upstream', data)

    def test_help_flag(self):
        rc, out, err = run_script('validate_prerequisites.py', '--help')
        self.assertEqual(rc, 0)
        self.assertIn('journey config', out.lower())

    def test_missing_config_returns_2(self):
        rc, out, err = run_script('validate_prerequisites.py')
        self.assertEqual(rc, 2)

    def test_nonexistent_config_returns_2(self):
        rc, out, err = run_script(
            'validate_prerequisites.py', '--config', '/nonexistent.json'
        )
        self.assertEqual(rc, 2)
        self.assertIn('not found', err.lower())

    def test_invalid_json_returns_2(self):
        with tempfile.NamedTemporaryFile(
            mode='w', suffix='.json', delete=False
        ) as f:
            f.write('{invalid json')
            path = f.name
        try:
            rc, out, err = run_script(
                'validate_prerequisites.py', '--config', path
            )
            self.assertEqual(rc, 2)
            self.assertIn('invalid json', err.lower())
        finally:
            Path(path).unlink()

    def test_gps_ai_example_passes(self):
        """The filled example journey-config.json should pass all checks."""
        config_path = PROJECT_DIR / 'assets' / 'journey-config.json'
        rc, out, err = run_script(
            'validate_prerequisites.py', '--config', str(config_path)
        )
        self.assertEqual(rc, 0, f"Example config should pass; stdout:\n{out}")
        self.assertIn('GATE: PROCEED', out)
        self.assertIn('BLOCKERS: 0', out)

    def test_empty_config_blocks_all_categories(self):
        with tempfile.NamedTemporaryFile(
            mode='w', suffix='.json', delete=False
        ) as f:
            json.dump({'journey_name': 'Test'}, f)
            path = f.name
        try:
            rc, out, err = run_script(
                'validate_prerequisites.py', '--config', path
            )
            self.assertEqual(rc, 1)
            self.assertIn('STOP', out)
            # All 10 categories should be BLOCKED
            self.assertEqual(out.count('[BLOCKED]'), 10)
        finally:
            Path(path).unlink()

    def test_welcome_hold_accepted_in_place_of_newsletter(self):
        """Pattern 4: welcome-hold at sign-up satisfies the upstream check."""
        config = json.loads(
            (PROJECT_DIR / 'assets' / 'journey-config.json').read_text()
        )
        config['upstream']['netlify']['newsletter_tag_in_applytags'] = False
        config['upstream']['netlify']['welcome_hold_in_applytags'] = True
        with tempfile.NamedTemporaryFile(
            mode='w', suffix='.json', delete=False
        ) as f:
            json.dump(config, f)
            path = f.name
        try:
            rc, out, err = run_script(
                'validate_prerequisites.py', '--config', path
            )
            self.assertNotIn('not confirmed in applyTags', out)
        finally:
            Path(path).unlink()

    def test_newsletter_tag_missing_blocks(self):
        """Missing ai-business-newsletter in applyTags must be a blocker."""
        config = json.loads(
            (PROJECT_DIR / 'assets' / 'journey-config.json').read_text()
        )
        config['upstream']['netlify']['newsletter_tag_in_applytags'] = False
        with tempfile.NamedTemporaryFile(
            mode='w', suffix='.json', delete=False
        ) as f:
            json.dump(config, f)
            path = f.name
        try:
            rc, out, err = run_script(
                'validate_prerequisites.py', '--config', path
            )
            self.assertEqual(rc, 1)
            self.assertIn('ai-business-newsletter', out)
            self.assertIn('applyTags', out)
        finally:
            Path(path).unlink()

    def test_tag_with_underscore_flagged(self):
        """Tags with underscores violate GPS-AI naming convention."""
        config = json.loads(
            (PROJECT_DIR / 'assets' / 'journey-config.json').read_text()
        )
        config['audience']['tags_pre_created'].append('bad_tag_name')
        with tempfile.NamedTemporaryFile(
            mode='w', suffix='.json', delete=False
        ) as f:
            json.dump(config, f)
            path = f.name
        try:
            rc, out, err = run_script(
                'validate_prerequisites.py', '--config', path
            )
            self.assertEqual(rc, 1)
            self.assertIn('underscore', out.lower())
        finally:
            Path(path).unlink()


class TestVerifyUtms(unittest.TestCase):
    """verify_utms.py - UTM parameter verification"""

    GOOD_URL = (
        'https://calendly.com/growth-and-profit/gps-ai-discovery-session'
        '?utm_source=mailchimp&utm_medium=email'
        '&utm_campaign=strategy-health-check-followup'
        '&utm_term=shc&utm_content=email-1-reframe'
    )

    def test_help_flag(self):
        rc, out, err = run_script('verify_utms.py', '--help')
        self.assertEqual(rc, 0)

    def test_good_url_passes(self):
        rc, out, err = run_script('verify_utms.py', self.GOOD_URL)
        self.assertEqual(rc, 0)
        self.assertIn('PASS', out)

    def test_missing_utm_content_fails(self):
        url = self.GOOD_URL.replace('&utm_content=email-1-reframe', '')
        rc, out, err = run_script('verify_utms.py', url)
        self.assertEqual(rc, 1)
        self.assertIn('FAIL', out)
        self.assertIn('utm_content', out)

    def test_missing_all_utms_fails(self):
        url = 'https://calendly.com/growth-and-profit/gps-ai-discovery-session'
        rc, out, err = run_script('verify_utms.py', url)
        self.assertEqual(rc, 1)
        # Should report all 5 missing
        self.assertIn('FAIL', out)

    def test_no_url_returns_2(self):
        rc, out, err = run_script('verify_utms.py')
        self.assertEqual(rc, 2)

    def test_expected_campaign_match(self):
        rc, out, err = run_script(
            'verify_utms.py',
            '--expected-campaign', 'strategy-health-check-followup',
            self.GOOD_URL,
        )
        self.assertEqual(rc, 0)

    def test_expected_campaign_mismatch_fails(self):
        rc, out, err = run_script(
            'verify_utms.py',
            '--expected-campaign', 'different-campaign',
            self.GOOD_URL,
        )
        self.assertEqual(rc, 1)
        self.assertIn('expected', out.lower())

    def test_wrong_source_warns(self):
        url = self.GOOD_URL.replace('utm_source=mailchimp', 'utm_source=other')
        rc, out, err = run_script('verify_utms.py', url)
        # Should pass overall but warn
        self.assertIn('WARNINGS', out)

    def test_uppercase_campaign_warns(self):
        url = self.GOOD_URL.replace(
            'strategy-health-check-followup', 'Strategy-Health-Check-Followup'
        )
        rc, out, err = run_script('verify_utms.py', url)
        self.assertIn('WARNINGS', out)


class TestGenerateKickoff(unittest.TestCase):
    """generate_kickoff.py - kick-off worksheet generator"""

    def test_help_flag(self):
        rc, out, err = run_script('generate_kickoff.py', '--help')
        self.assertEqual(rc, 0)

    def test_no_input_returns_2(self):
        rc, out, err = run_script('generate_kickoff.py')
        self.assertEqual(rc, 2)

    def test_cli_flags_produce_output(self):
        rc, out, err = run_script(
            'generate_kickoff.py',
            '--journey-name', 'Test Journey',
            '--purpose', 'Test the skill build process end to end',
            '--who-enters', 'test users',
            '--primary-metric', 'pass rate',
            '--trigger-tag', 'source-test',
            '--utm-campaign', 'test-campaign',
            '--utm-term', 'test',
        )
        self.assertEqual(rc, 0)
        self.assertIn('Test Journey', out)
        self.assertIn('source-test', out)
        self.assertIn('test-campaign', out)

    def test_json_input(self):
        data = {
            'journey_name': 'JSON Input Test',
            'purpose': 'Verify JSON input path produces valid output',
            'who_enters': 'test users',
            'primary_metric': 'completion rate',
            'trigger_tag': 'source-json-test',
            'utm_campaign': 'json-test-campaign',
            'utm_term': 'jtc',
        }
        with tempfile.NamedTemporaryFile(
            mode='w', suffix='.json', delete=False
        ) as f:
            json.dump(data, f)
            path = f.name
        try:
            rc, out, err = run_script(
                'generate_kickoff.py', '--from-json', path
            )
            self.assertEqual(rc, 0)
            self.assertIn('JSON Input Test', out)
            self.assertIn('source-json-test', out)
        finally:
            Path(path).unlink()

    def test_output_to_file(self):
        with tempfile.NamedTemporaryFile(
            mode='w', suffix='.md', delete=False
        ) as f:
            out_path = f.name
        try:
            rc, out, err = run_script(
                'generate_kickoff.py',
                '--journey-name', 'File Output Test',
                '--purpose', 'Verify file output path',
                '--who-enters', 'test',
                '--primary-metric', 'pass',
                '--trigger-tag', 'source-test',
                '--utm-campaign', 'test',
                '--utm-term', 'tst',
                '--output', out_path,
            )
            self.assertEqual(rc, 0)
            content = Path(out_path).read_text()
            self.assertIn('File Output Test', content)
        finally:
            Path(out_path).unlink()


def _real_skill_file(*parts):
    """The installed copy of another skill's file, or None (tests then skip)."""
    sys.path.insert(0, str(SCRIPTS_DIR))
    import fill_signoff
    return fill_signoff.find(fill_signoff.skill_roots(), *parts)


class TestFillSignoff(unittest.TestCase):
    """fill_signoff.py - Andrew's sign-off read from the contact skill"""

    def setUp(self):
        import shutil
        contact = _real_skill_file('gps-ai-contact-and-cta-standards', 'SKILL.md')
        bio = _real_skill_file('gps-ai-document-style-system', 'scripts', 'bio.js')
        if not contact or not bio or not shutil.which('node'):
            self.skipTest('contact skill, bio.js or Node not available here')
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / 'gps-ai-contact-and-cta-standards').mkdir()
        (self.root / 'gps-ai-document-style-system' / 'scripts').mkdir(parents=True)
        self.contact_text = contact.read_text(encoding='utf-8')
        self.contact = self.root / 'gps-ai-contact-and-cta-standards' / 'SKILL.md'
        self.contact.write_text(self.contact_text, encoding='utf-8')
        shutil.copy(bio, self.root / 'gps-ai-document-style-system' / 'scripts' / 'bio.js')
        self.draft = self.root / 'draft.md'
        self.draft.write_text('- Andrew\n\n{{ANDREW_SIGNOFF}}\n\nP.S. Book.\n', encoding='utf-8')

    def tearDown(self):
        self.tmp.cleanup()

    def run_fill(self, *args):
        return run_script('fill_signoff.py', '--skills-root', str(self.root), *args)

    def test_help_flag(self):
        rc, out, err = run_script('fill_signoff.py', '--help')
        self.assertEqual(rc, 0)
        self.assertIn('sign-off', out.lower())

    def test_print_reads_contact_skill(self):
        rc, out, err = self.run_fill('--print')
        self.assertEqual(rc, 0, err)
        lines = out.strip().split('\n')
        self.assertEqual(len(lines), 3)
        self.assertTrue(lines[0].startswith('Andrew Cooke · '))
        self.assertIn('GAICD', lines[1])
        self.assertIn('@', lines[2])

    def test_fill_replaces_marker(self):
        rc, out, err = self.run_fill(str(self.draft))
        self.assertEqual(rc, 0, err)
        text = self.draft.read_text(encoding='utf-8')
        self.assertNotIn('{{ANDREW_SIGNOFF}}', text)
        self.assertIn('*Andrew Cooke · ', text)
        self.assertIn('P.S. Book.', text)

    def test_change_in_contact_skill_reaches_draft(self):
        self.contact.write_text(self.contact_text.replace('London Business School MBA', 'LBS MBA TEST'),
                                encoding='utf-8')
        rc, out, err = self.run_fill('--print')
        self.assertEqual(rc, 0, err)
        self.assertIn('LBS MBA TEST', out)

    def test_no_marker_returns_2(self):
        self.draft.write_text('- Andrew\n', encoding='utf-8')
        rc, out, err = self.run_fill(str(self.draft))
        self.assertEqual(rc, 2)

    def test_marker_sharing_a_line_returns_2(self):
        self.draft.write_text('Regards {{ANDREW_SIGNOFF}}\n', encoding='utf-8')
        rc, out, err = self.run_fill(str(self.draft))
        self.assertEqual(rc, 2)
        self.assertIn('{{ANDREW_SIGNOFF}}', self.draft.read_text(encoding='utf-8'))

    def test_broken_section1_stops_and_fills_nothing(self):
        self.contact.write_text(self.contact_text.replace('| Title, short |', '| Title short |'),
                                encoding='utf-8')
        rc, out, err = self.run_fill(str(self.draft))
        self.assertEqual(rc, 1)
        self.assertIn('STOPPED', err)
        self.assertIn('{{ANDREW_SIGNOFF}}', self.draft.read_text(encoding='utf-8'))

    def test_spare_copy_fallback_stops(self):
        self.contact.write_text(self.contact_text.replace('### Short\n', '### Shortish\n'),
                                encoding='utf-8')
        rc, out, err = self.run_fill(str(self.draft))
        self.assertEqual(rc, 1)
        self.assertIn('spare', err)
        self.assertIn('{{ANDREW_SIGNOFF}}', self.draft.read_text(encoding='utf-8'))

    def test_mention_in_backticks_is_left_alone(self):
        self.draft.write_text('Note: `{{ANDREW_SIGNOFF}}` marks it.\n\n{{ANDREW_SIGNOFF}}\n', encoding='utf-8')
        rc, out, err = self.run_fill(str(self.draft))
        self.assertEqual(rc, 0, err)
        text = self.draft.read_text(encoding='utf-8')
        self.assertIn('`{{ANDREW_SIGNOFF}}`', text)
        self.assertEqual(text.count('{{ANDREW_SIGNOFF}}'), 1)

    def test_whole_template_copy_fills_three_emails(self):
        self.draft.write_text((PROJECT_DIR / 'assets' / 'email-copy-template.md').read_text(encoding='utf-8'),
                              encoding='utf-8')
        rc, out, err = self.run_fill(str(self.draft))
        self.assertEqual(rc, 0, err)
        self.assertIn('3 place(s)', out)

    def test_output_onto_template_is_refused(self):
        fake = self.root / 'assets'
        fake.mkdir()
        target = fake / 'email-copy-template.md'
        target.write_text('original\n', encoding='utf-8')
        rc, out, err = self.run_fill(str(self.draft), '-o', str(target))
        self.assertEqual(rc, 2)
        self.assertEqual(target.read_text(encoding='utf-8'), 'original\n')

    def test_both_values_come_from_one_contact_copy(self):
        # A changed title and Short form in the test copy must both show:
        # never the title from one copy and the Short form from another.
        self.contact.write_text(self.contact_text
                                .replace('| Title, short | Founder & MD, GPS-AI |', '| Title, short | Founder TEST, GPS-AI |')
                                .replace('London Business School MBA', 'LBS MBA TEST'), encoding='utf-8')
        rc, out, err = self.run_fill('--print')
        self.assertEqual(rc, 0, err)
        self.assertIn('Founder TEST', out)
        self.assertIn('LBS MBA TEST', out)

    def test_template_itself_is_refused(self):
        rc, out, err = run_script('fill_signoff.py', str(PROJECT_DIR / 'assets' / 'email-copy-template.md'))
        self.assertEqual(rc, 2)


if __name__ == '__main__':
    unittest.main(verbosity=2)
