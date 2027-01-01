"""Preview or create the maintainer-approved issue backlog; never assigns contributors."""
import argparse, json, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
REPO = 'faizan200991/DataForge-ML'
MILESTONES = {'gate':('v1.0 - Open-source release','Educational release readiness and documented limitations.'), 'next':('v1.1 - Community improvements','Post-release improvements to usability, reliability and extensibility.')}

def gh(*args, parse=False):
    result = subprocess.run(['gh', *args], check=True, capture_output=True, encoding='utf-8', text=True)
    return json.loads(result.stdout) if parse else result.stdout.strip()

def entries():
    for line in (ROOT/'planning/backlog.tsv').read_text(encoding='utf-8').splitlines():
        category, difficulty, stage, title, paths, context, *checks = line.split('|')
        assert len(checks)==3 and stage in MILESTONES
        labels = [category, 'help wanted', 'enhancement' if category in ('frontend','backend','machine learning','data pipeline') else category]
        if difficulty=='easy': labels.append('good first issue')
        if stage=='gate': labels.append('priority: high')
        if 'security' in title.lower() or any(s in title.lower() for s in ('abuse controls','tampering','vulnerabilities','resource-bound')): labels.append('security')
        if category=='machine learning': labels.append('benchmark')
        labels=list(dict.fromkeys(labels))
        body = '\n'.join(['## Context',context,'','## Scope',f'Likely files: `{paths.replace("; ","`, `")}`.',f'Difficulty: {difficulty}.','', '## Acceptance criteria', *[f'- [ ] {c}' for c in checks], '- [ ] Include tests or reproducible verification evidence and update relevant documentation.', '', '## Contribution notes','Comment on this issue before starting so the maintainer can coordinate work. Keep changes focused; do not publish raw URL datasets, real credit records, credentials or unverified performance claims. Link your PR to this issue.'])
        yield dict(title=title, body=body, labels=labels, milestone=MILESTONES[stage][0])

def main():
    p=argparse.ArgumentParser(); p.add_argument('--apply',action='store_true'); p.add_argument('--limit',type=int,default=35,help='Maximum new issues to create this run'); a=p.parse_args()
    items=list(entries()); assert len(items)==35 and len({x['title'] for x in items})==35
    if not a.apply:
        for i,x in enumerate(items,1): print(f'{i:02}. {x["title"]} [{", ".join(x["labels"])}] — {x["milestone"]}')
        print('\nDry run only; use --apply to create missing issues.'); return
    if not 1<=a.limit<=35: p.error('--limit must be 1–35')
    owner=gh('api','user','--jq','.login')
    info=gh('repo','view',REPO,'--json','nameWithOwner,visibility',parse=True)
    if owner.lower()!='faizan200991' or info['nameWithOwner'].lower()!=REPO.lower() or info['visibility']!='PUBLIC': raise SystemExit('Incorrect owner or repository; refusing to change it.')
    labels={x['name'] for x in gh('label','list','--repo',REPO,'--limit','100','--json','name',parse=True)}
    missing={l for x in items for l in x['labels']}-labels
    if missing: raise SystemExit(f'Missing required labels: {sorted(missing)}. Create these before proceeding.')
    ms=gh('api',f'repos/{REPO}/milestones?state=all&per_page=100','--paginate','--slurp',parse=True)
    names={m['title']:m['state'] for page in ms for m in page}
    for title,desc in MILESTONES.values():
        if title not in names: gh('api','--method','POST',f'repos/{REPO}/milestones','-f',f'title={title}','-f',f'description={desc}')
        elif names[title]!='open': raise SystemExit(f'Milestone {title} is closed; reopen or review before proceeding.')
    seen={i['title'].casefold() for i in gh('issue','list','--repo',REPO,'--state','all','--limit','1000','--json','title',parse=True)}
    created=0
    for x in items:
        if x['title'].casefold() in seen: print('SKIP:',x['title']); continue
        if created>=a.limit: break
        print(gh('issue','create','--repo',REPO,'--title',x['title'],'--body',x['body'],'--milestone',x['milestone'],*[v for l in x['labels'] for v in ('--label',l)]),flush=True)
        created+=1
    print(f'Created {created} new issues. Existing issues left unchanged.')
if __name__=='__main__': main()
