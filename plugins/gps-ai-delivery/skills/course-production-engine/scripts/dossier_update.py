#!/usr/bin/env python3
"""
dossier_update.py - read and update a Production Dossier.

The Dossier is a Markdown file with an authoritative fenced YAML state block. This script reads that
block, applies one update, and regenerates the whole file (state block plus rendered human tables)
so the rendered view never drifts from the state.

Commands:
  show
  set-course     --field FIELD --value VALUE
  add-item       --id ID --name NAME --stage N --cluster C --module M --artefact A --typing T --routed-to R
  set-status     --id ID --status STATUS
  set-validation --id ID --flag FLAG --value true|false
  set-gate       --id GID --state STATE [--description D] [--type soft|hard]
  add-decision   --date D --decision TEXT [--rationale TEXT]

Usage:
  python dossier_update.py <dossier.md> <command> [options]
"""
import sys
import re
import argparse
import yaml

STATUSES = ['not_started', 'drafted', 'in_review', 'validated', 'packaged']
VAL_FLAGS = ['pass1_source_fidelity', 'pass2_precision', 'pass3_house_style', 'pass4_mece', 'programmatic']
GATE_STATES = ['pending', 'passed', 'failed']

INTRO = ("Single source of truth for this course. The YAML state block below is authoritative. The\n"
         "human-readable sections beneath it are rendered from the state block and regenerated on every\n"
         "update. Do not edit the rendered sections by hand; edit the state block.")


def read_dossier(path):
    text = open(path, encoding='utf-8').read()
    tm = re.match(r'#\s*Production Dossier:\s*(.*)', text)
    title = tm.group(1).strip() if tm else 'Untitled'
    blocks = re.findall(r'```yaml\n(.*?)```', text, re.S)
    if not blocks:
        raise SystemExit('No YAML state block found in ' + path)
    state = yaml.safe_load(blocks[0]) or {}
    state.setdefault('course', {})
    state.setdefault('architecture', {})
    state.setdefault('gates', [])
    state.setdefault('items', [])
    state.setdefault('decisions', [])
    return title, state


def find_item(state, item_id):
    for it in state['items']:
        if it.get('id') == item_id:
            return it
    return None


def render(title, state):
    course = state.get('course') or {}
    h1 = course.get('title') or title
    sy = yaml.safe_dump(state, sort_keys=False, allow_unicode=True).rstrip('\n')
    items = state.get('items') or []
    counts = {s: 0 for s in STATUSES}
    for it in items:
        counts[it.get('status', 'not_started')] = counts.get(it.get('status', 'not_started'), 0) + 1
    gates = state.get('gates') or []
    decisions = state.get('decisions') or []
    kd = course.get('key_dates') or {}

    out = []
    out.append('# Production Dossier: %s' % h1)
    out.append('')
    out.append(INTRO)
    out.append('')
    out.append('## State (authoritative)')
    out.append('')
    out.append('```yaml')
    out.append(sy)
    out.append('```')
    out.append('')
    out.append('---')
    out.append('')
    out.append('## Summary (rendered)')
    out.append('')
    out.append('- Title: %s' % (course.get('title') or ''))
    out.append('- Modality and blueprint: %s | %s' % (course.get('modality') or '', course.get('blueprint') or ''))
    out.append('- Operator: %s' % (course.get('operator') or ''))
    out.append('- Accreditation target: %s' % (course.get('accreditation_target') or ''))
    out.append('- Key dates: deadline %s | urgency %s' % (kd.get('deadline') or '-', kd.get('urgency_anchor') or '-'))
    out.append('- Items by status: not started %d | drafted %d | in review %d | validated %d | packaged %d' % (
        counts['not_started'], counts['drafted'], counts['in_review'], counts['validated'], counts['packaged']))
    gsumm = ', '.join('%s=%s' % (g.get('id'), g.get('state')) for g in gates) or 'none recorded'
    out.append('- Gates: %s' % gsumm)
    out.append('')
    out.append('## Item register (rendered)')
    out.append('')
    out.append('| ID | Stage | Cluster | Module | Artefact | Typing | Routed to | Status | Validation | Output |')
    out.append('|---|---|---|---|---|---|---|---|---|---|')
    for it in items:
        val = it.get('validation') or {}
        nflags = sum(1 for f in VAL_FLAGS if val.get(f))
        out.append('| %s | %s | %s | %s | %s | %s | %s | %s | %d/5 | %s |' % (
            it.get('id', ''), it.get('stage', ''), it.get('cluster', ''), it.get('module', ''),
            it.get('artefact_type', ''), it.get('typing', ''), it.get('routed_to', ''),
            it.get('status', ''), nflags, it.get('output_path', '') or ''))
    out.append('')
    out.append('## Gate log (rendered)')
    out.append('')
    out.append('| ID | Description | Type | State |')
    out.append('|---|---|---|---|')
    for g in gates:
        out.append('| %s | %s | %s | %s |' % (g.get('id', ''), g.get('description', ''), g.get('type', ''), g.get('state', '')))
    out.append('')
    out.append('## Decision log (rendered)')
    out.append('')
    out.append('| Date | Decision | Rationale |')
    out.append('|---|---|---|')
    for d in decisions:
        out.append('| %s | %s | %s |' % (d.get('date', ''), d.get('decision', ''), d.get('rationale', '')))
    out.append('')
    return '\n'.join(out)


def write_dossier(path, title, state):
    open(path, 'w', encoding='utf-8').write(render(title, state))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('dossier')
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('show')
    p = sub.add_parser('set-course'); p.add_argument('--field', required=True); p.add_argument('--value', required=True)
    p = sub.add_parser('add-item')
    for a in ['id', 'name', 'stage', 'cluster', 'module', 'artefact', 'typing', 'routed-to']:
        p.add_argument('--' + a, default='')
    p = sub.add_parser('set-status'); p.add_argument('--id', required=True); p.add_argument('--status', required=True)
    p = sub.add_parser('set-validation'); p.add_argument('--id', required=True); p.add_argument('--flag', required=True); p.add_argument('--value', required=True)
    p = sub.add_parser('set-gate'); p.add_argument('--id', required=True); p.add_argument('--state', required=True); p.add_argument('--description', default=''); p.add_argument('--type', default='soft')
    p = sub.add_parser('add-decision'); p.add_argument('--date', required=True); p.add_argument('--decision', required=True); p.add_argument('--rationale', default='')
    args = ap.parse_args()

    title, state = read_dossier(args.dossier)

    if args.cmd == 'show':
        print(render(title, state))
        return

    if args.cmd == 'set-course':
        state['course'][args.field] = args.value

    elif args.cmd == 'add-item':
        if find_item(state, args.id):
            raise SystemExit('item id already exists: ' + args.id)
        state['items'].append({
            'id': args.id, 'name': args.name, 'stage': args.stage, 'cluster': args.cluster,
            'module': args.module, 'artefact_type': args.artefact, 'typing': args.typing,
            'source_ref': '', 'routed_to': getattr(args, 'routed_to'), 'status': 'not_started',
            'validation': {f: False for f in VAL_FLAGS},
            'output_path': '', 'version': '', 'notes': ''})

    elif args.cmd == 'set-status':
        if args.status not in STATUSES:
            raise SystemExit('invalid status: ' + args.status)
        it = find_item(state, args.id)
        if it is None:
            raise SystemExit('no such item: ' + args.id)
        if args.status == 'validated':
            val = it.get('validation') or {}
            if not all(val.get(f) for f in VAL_FLAGS):
                raise SystemExit('cannot set validated: not all validation flags are true')
        it['status'] = args.status

    elif args.cmd == 'set-validation':
        if args.flag not in VAL_FLAGS:
            raise SystemExit('invalid flag: ' + args.flag)
        it = find_item(state, args.id)
        if it is None:
            raise SystemExit('no such item: ' + args.id)
        it.setdefault('validation', {f: False for f in VAL_FLAGS})[args.flag] = (args.value.lower() == 'true')

    elif args.cmd == 'set-gate':
        if args.state not in GATE_STATES:
            raise SystemExit('invalid gate state: ' + args.state)
        g = next((x for x in state['gates'] if x.get('id') == args.id), None)
        if g:
            g['state'] = args.state
        else:
            state['gates'].append({'id': args.id, 'description': args.description, 'type': args.type, 'state': args.state})

    elif args.cmd == 'add-decision':
        state['decisions'].append({'date': args.date, 'decision': args.decision, 'rationale': args.rationale})

    write_dossier(args.dossier, title, state)
    print('updated:', args.cmd)


if __name__ == '__main__':
    main()
