"""Configure the owner-approved repository via authenticated GitHub CLI. Safe to rerun."""
import json
import subprocess
import sys

REPO=sys.argv[1] if len(sys.argv)>1 else 'faizan200991/DataForge-ML'
DESC='Open-source tabular ML toolkit for data validation, EDA, reproducible model benchmarking, explainability and REST inference.'
TOPICS=['machine-learning','data-science','python','scikit-learn','fastapi','data-analysis','eda','model-evaluation','explainable-ai','jupyter-notebook','mlops','open-source']
LABELS={
 'data pipeline':('0366d6','Dataset ingestion and preprocessing'), 'machine learning':('5319e7','Model training and evaluation'), 'visualization':('0e8a16','Plots and dashboard charts'), 'backend':('1d76db','API and services'), 'frontend':('c5def5','Dashboard and UI'), 'testing':('bfdadc','Tests and validation'), 'documentation':('0075ca','Guides and examples'), 'good first issue':('7057ff','Suitable for new contributors'), 'help wanted':('008672','Community contributions welcome'), 'enhancement':('a2eeef','New feature or request'), 'bug':('d73a4a','Something is not working'), 'security':('b60205','Security and privacy'), 'priority: high':('d93f0b','High priority'), 'benchmark':('fbca04','Reproducibility and metrics'), 'infrastructure':('c2e0c6','CI and distribution')}
MILESTONES={'v0.1 - Reproducible benchmarks':'Validate datasets, run notebooks and publish metrics.','v0.2 - Inference API':'Serve reviewed model artifacts with reliable input validation.','v0.3 - Dashboard':'Present actual benchmark outputs and prediction workflow.','v1.0 - Open-source release':'Document, test and distribute a stable release.'}
ISSUES=[
('Verify UCI dataset adapters and feature schemas','Run notebook 01 for all four datasets. Confirm expected target mapping, record counts, exclusion of IDs and leakage features, and domain-disjoint phishing split. Document any differences.',['data pipeline','testing','priority: high'],0),
('Run reproducible training and publish benchmark report','Execute notebooks 02–04; review EDA, CV metrics, held-out winner metrics and model sizes. Add report-only artifacts and cite dataset licenses. Never publish raw URLs.',['machine learning','benchmark','priority: high'],0),
('Add dataset adapter integration tests','Create opt-in network integration tests for UCI adapters; keep default CI offline. Assert schema and label mappings.',['testing','data pipeline','help wanted'],0),
('Document model limitations and class definitions','Add dataset-specific model cards documenting data provenance, class meaning, validation limits and non-production use.',['documentation','good first issue'],0),
('Add API contract tests','Test prediction validation, missing models, and deterministic inference with synthetic local artifacts. Do not load external pickles.',['backend','testing','help wanted'],1),
('Add bounded batch inference endpoint','Design a request size limit, per-record validation and documented errors. Add automated tests and examples.',['backend','enhancement','help wanted'],1),
('Add Docker distribution for inference API','Create a small Docker image with pinned dependencies, non-root execution and documented artifact mount.',['infrastructure','backend','help wanted'],1),
('Build benchmark overview dashboard','Create React overview that reads report JSON, shows per-dataset metrics and clearly differentiates CV and test scores. No fake results.',['frontend','visualization','enhancement'],2),
('Build dataset comparison and EDA views','Render exported class balance, missing values and correlation figures with accessible captions and mobile layout.',['frontend','visualization','help wanted'],2),
('Create an API prediction playground','Use per-model schema to build validated input controls and display class meaning and limitations.',['frontend','backend','enhancement'],2),
('Add a Python quickstart and JavaScript API example','Document local installation and a synthetic request matching an actual exported model schema.',['documentation','good first issue'],3),
('Prepare release checklist and model artifact manifest','Verify licenses, hashes, versions, tests, model cards and artifact sizes; publish only reviewed artifacts.',['infrastructure','security','documentation'],3),
('Add an additional public dataset proposal','Propose a licensed tabular dataset with target, leakage audit, source and validation protocol. Implement only after maintainer review.',['data pipeline','good first issue','help wanted'],3)]

def gh(*args,parse=False):
    r=subprocess.run(['gh',*args],check=True,capture_output=True,text=True,encoding='utf-8'); return json.loads(r.stdout) if parse else r.stdout.strip()
def main():
    owner=gh('api','user','--jq','.login'); info=gh('repo','view',REPO,'--json','nameWithOwner,visibility',parse=True)
    if info['nameWithOwner'].split('/')[0].lower()!=owner.lower() or info['visibility']!='PUBLIC': raise SystemExit('Refusing to configure a repo not owned by authenticated user or not public.')
    gh('repo','edit',REPO,'--description',DESC,'--enable-issues','--enable-discussions',*[v for t in TOPICS for v in ('--add-topic',t)])
    for name,(color,desc) in LABELS.items(): gh('label','create',name,'--repo',REPO,'--color',color,'--description',desc,'--force')
    existing=gh('api',f'repos/{REPO}/milestones?state=all&per_page=100','--paginate','--slurp',parse=True); names={m['title'] for page in existing for m in page}
    for title,desc in MILESTONES.items():
        if title not in names: gh('api','--method','POST',f'repos/{REPO}/milestones','-f',f'title={title}','-f',f'description={desc}')
    existing=gh('issue','list','--repo',REPO,'--state','all','--limit','1000','--json','title',parse=True); names={i['title'] for i in existing}
    for title,body,labels,m in ISSUES:
        if title not in names: print(gh('issue','create','--repo',REPO,'--title',title,'--body',body,'--milestone',list(MILESTONES)[m],*[v for l in labels for v in ('--label',l)]),flush=True)
    print('Repository metadata, labels, milestones and issues configured.')
if __name__=='__main__': main()
