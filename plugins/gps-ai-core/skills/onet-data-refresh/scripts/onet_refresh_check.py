"""
onet_refresh_check.py v1.0 (Jul 2026) - O*NET release diff for the AI Workforce Planner.

Run when a new O*NET release lands (Feb/May/Aug/Nov):
  1. Andrew downloads the Excel release from onetcenter.org and unzips it.
  2. python onet_refresh_check.py <current-release-dir> <new-release-dir>
     e.g. python onet_refresh_check.py db_31_0_excel/ <new-release-dir>/

Reports what changed in the data that feeds the scoring library, and whether
any task flips the IM>=3.0 threshold (enters or leaves the working set).
The VERDICT line says whether the scored library needs a new version; the
onet-data-refresh skill explains what each count means for the library.
"""
import sys
from onet_data import rows

def load(source):
    occ = {r['O*NET-SOC Code']: r['Title'] for r in rows(source, 'Occupation_Data')}
    ts = {int(r['Task ID']): (r['O*NET-SOC Code'], r['Task']) for r in rows(source, 'Task_Statements')}
    im = {(r['O*NET-SOC Code'], int(r['Task ID'])): float(r['Data Value'])
          for r in rows(source, 'Task_Ratings') if r['Scale ID'] == 'IM'}
    jz = {r['O*NET-SOC Code']: int(r['Job Zone']) for r in rows(source, 'Job_Zones')}
    return occ, ts, im, jz

def main(old, new):
    print(f'OLD: {old}\nNEW: {new}\n')
    o_occ, o_ts, o_im, o_jz = load(old)
    n_occ, n_ts, n_im, n_jz = load(new)
    add_occ = set(n_occ) - set(o_occ); rem_occ = set(o_occ) - set(n_occ)
    ren = [c for c in set(o_occ) & set(n_occ) if o_occ[c] != n_occ[c]]
    print(f'Occupations: +{len(add_occ)} / -{len(rem_occ)} / {len(ren)} retitled')
    add_t = set(n_ts) - set(o_ts); rem_t = set(o_ts) - set(n_ts)
    rew = [t for t in set(o_ts) & set(n_ts) if o_ts[t][1] != n_ts[t][1]]
    print(f'Tasks: +{len(add_t)} / -{len(rem_t)} / {len(rew)} reworded')
    common = set(o_im) & set(n_im)
    vdiff = [k for k in common if abs(o_im[k] - n_im[k]) > 1e-9]
    flips = [k for k in common if (o_im[k] >= 3.0) != (n_im[k] >= 3.0)]
    print(f'IM ratings changed: {len(vdiff)} | IM>=3.0 threshold FLIPS: {len(flips)}')
    affected = sorted({k[0] for k in flips} |
                      {o_ts[t][0] for t in rem_t if t in o_ts} |
                      {n_ts[t][0] for t in add_t if t in n_ts} |
                      {o_ts[t][0] for t in rew})
    print(f'Occupations whose task tables would change: {len(affected)}')
    for s in affected[:25]:
        print('  ', s, n_occ.get(s) or o_occ.get(s))
    jzc = [(s, o_jz[s], n_jz[s]) for s in set(o_jz) & set(n_jz) if o_jz[s] != n_jz[s]]
    print(f'Job Zone changes: {len(jzc)}')
    print('\nVERDICT:', 'Library update needed - tasks added, removed, reworded or crossing IM>=3.0.'
          if flips or rem_t or rew or add_t
          else 'No scored tasks affected - record the release; no re-score needed.')

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
