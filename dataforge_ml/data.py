import json
import re
from pathlib import Path
from typing import Protocol
from urllib.parse import urlsplit
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, StratifiedGroupKFold

SEED = 42
SPECS = {
    'phishing': {'id': 967, 'target': 'Label', 'positive': 'phishing', 'source': 'https://archive.ics.uci.edu/dataset/967/phiusil-phishing-url-dataset'},
    'shoppers': {'id': 468, 'target': 'Revenue', 'positive': 'purchase', 'source': 'https://archive.ics.uci.edu/dataset/468/online'},
    'maintenance': {'id': 601, 'target': 'Machine failure', 'positive': 'machine failure', 'source': 'https://archive.ics.uci.edu/dataset/601/ai4i'},
    'credit': {'id': 350, 'target': 'default payment next month', 'positive': 'default', 'source': 'https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients'},
}


class DatasetAdapter(Protocol):
    source: str
    target: str

    def clean(self, raw: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series, pd.Series | None]: ...

    def split(self, X: pd.DataFrame, y: pd.Series, groups: pd.Series | None) -> tuple[np.ndarray, np.ndarray]: ...


class MaintenanceAdapter:
    source = SPECS['maintenance']['source']
    target = SPECS['maintenance']['target']

    def clean(self, raw):
        raw = raw.copy()
        raw.columns = [norm(c) for c in raw.columns]
        if raw.columns.duplicated().any():
            raise ValueError('Duplicate normalized column names')
        target = norm(self.target)
        raw = raw.dropna(subset=[target]).reset_index(drop=True)
        y = binary(raw[target])
        X = raw.drop(columns=[target]).drop(
            columns=['uid', 'udi', 'product_id', 'twf', 'hdf', 'pwf', 'osf', 'rnf'],
            errors='ignore',
        )
        hashes = pd.util.hash_pandas_object(X, index=False)
        tmp = pd.DataFrame({'h': hashes, 'y': y})
        good = tmp.groupby('h')['y'].transform('nunique').eq(1) & ~tmp['h'].duplicated()
        X = X.loc[good]
        y = y.loc[good]
        X = X.replace([np.inf, -np.inf], np.nan)
        for c in X.select_dtypes(exclude='number'):
            X[c] = X[c].map(lambda v: str(v) if pd.notna(v) else np.nan).astype(object)
        return X.reset_index(drop=True), y.reset_index(drop=True), None

    def split(self, X, y, groups):
        return train_test_split(
            np.arange(len(X)), test_size=.2, stratify=y, random_state=SEED,
        )


ADAPTERS: dict[str, DatasetAdapter] = {'maintenance': MaintenanceAdapter()}


def norm(s):
    return re.sub(r'[^a-z0-9]+', '_', str(s).strip().lower()).strip('_')

def url_features(value):
    """Local string parsing only; never connects to the URL."""
    s = str(value).strip()
    try:
        u = urlsplit(s if '://' in s else 'http://' + s)
        host = (u.hostname or '').lower().rstrip('.')
    except ValueError:
        return None, None
    if not host:
        return None, None
    import tldextract
    ext = _extractor()(host)
    group = ext.top_domain_under_public_suffix or host
    f = {'url_length': len(s), 'host_length': len(host), 'path_length': len(u.path),
         'query_length': len(u.query), 'dot_count': s.count('.'), 'hyphen_count': s.count('-'),
         'digit_count': sum(c.isdigit() for c in s), 'at_count': s.count('@'),
         'percent_count': s.count('%'), 'slash_count': s.count('/'), 'https': int(u.scheme.lower() == 'https'),
         'subdomain_count': len(ext.subdomain.split('.')) if ext.subdomain else 0,
         'has_query': int(bool(u.query)), 'host_digit_count': sum(c.isdigit() for c in host)}
    return f, group

from functools import lru_cache
@lru_cache(maxsize=1)
def _extractor():
    import tldextract
    return tldextract.TLDExtract(suffix_list_urls=(), cache_dir=None, include_psl_private_domains=True)

def binary(s):
    values = s.astype(str).str.strip().str.lower().map({'true':1,'false':0,'1':1,'0':0,'1.0':1,'0.0':0})
    if values.isna().any():
        raise ValueError(f'Unexpected target values: {s[values.isna()].unique()[:10]}')
    return values.astype(int)

def prepare(key, raw):
    if key in ADAPTERS:
        return ADAPTERS[key].clean(raw)
    raw = raw.copy()
    raw.columns = [norm(c) for c in raw.columns]
    if raw.columns.duplicated().any():
        raise ValueError('Duplicate normalized column names')
    target = norm(SPECS[key]['target'])
    if key == 'credit' and target not in raw:
        target = next((c for c in ['y','default_payment_next_month','default'] if c in raw), target)
    raw = raw.dropna(subset=[target]).reset_index(drop=True)
    y = binary(raw[target])
    groups = None
    if key == 'phishing':
        y = 1-y
        urls = raw['url'].dropna().astype(str).str.strip()
        idx = urls.index
        data = [url_features(v) for v in urls]
        keep = [i for i,(f,g) in enumerate(data) if f is not None]
        ix = idx[keep]
        X = pd.DataFrame([data[i][0] for i in keep], index=ix)
        groups = pd.Series([data[i][1] for i in keep], index=ix)
        # Identical URL strings are deduplicated; conflicting labels are removed.
        tmp = pd.DataFrame({'url': urls.loc[ix], 'y': y.loc[ix]})
        good = tmp.groupby('url')['y'].transform('nunique').eq(1) & ~tmp['url'].duplicated()
        ix = tmp.index[good]; X=X.loc[ix]; y=y.loc[ix]; groups=groups.loc[ix]
    else:
        X = raw.drop(columns=[target])
        if key == 'shoppers':
            X = X.drop(columns=['pagevalues','page_values'], errors='ignore')
            for c in ['month','visitortype','visitor_type','weekend','operatingsystems','browser','region','traffictype','operating_systems','traffic_type']:
                if c in X: X[c] = X[c].astype('string').astype(object)
        elif key == 'credit':
            X = X.drop(columns=['id','sex','education','marriage','age','x2','x3','x4','x5'], errors='ignore')
        # Remove exact duplicate records and all conflicting feature/label duplicates.
        hashes = pd.util.hash_pandas_object(X, index=False)
        tmp = pd.DataFrame({'h':hashes,'y':y})
        good = tmp.groupby('h')['y'].transform('nunique').eq(1) & ~tmp['h'].duplicated()
        X=X.loc[good]; y=y.loc[good]
    X = X.replace([np.inf,-np.inf],np.nan)
    for c in X.select_dtypes(exclude='number'):
        X[c] = X[c].map(lambda v: str(v) if pd.notna(v) else np.nan).astype(object)
    X = X.reset_index(drop=True); y=y.reset_index(drop=True)
    if groups is not None: groups=groups.reset_index(drop=True)
    return X,y,groups

def fetch_and_split(key, root, phishing_cap=60000):
    from ucimlrepo import fetch_ucirepo
    root=Path(root); root.mkdir(parents=True,exist_ok=True)
    ds=fetch_ucirepo(id=SPECS[key]['id'])
    raw=ds.data.original.copy()
    if key=='phishing' and phishing_cap and len(raw)>phishing_cap:
        label_col=next(c for c in raw if norm(c)=='label')
        raw,_=train_test_split(raw,train_size=phishing_cap,stratify=raw[label_col],random_state=SEED)
    X,y,g=prepare(key,raw)
    if key in ADAPTERS:
        tr,te=ADAPTERS[key].split(X,y,g)
    elif g is not None:
        tr,te=next(StratifiedGroupKFold(n_splits=5,shuffle=True,random_state=SEED).split(X,y,g))
        assert not set(g.iloc[tr]) & set(g.iloc[te])
    else:
        tr,te=train_test_split(np.arange(len(X)),test_size=.2,stratify=y,random_state=SEED)
    out=root/key; out.mkdir(exist_ok=True)
    # Pickles are locally produced, not downloaded or accepted from untrusted sources.
    pd.to_pickle({'X':X.iloc[tr].reset_index(drop=True),'y':y.iloc[tr].reset_index(drop=True),'groups':None if g is None else g.iloc[tr].reset_index(drop=True)},out/'train.pkl')
    pd.to_pickle({'X':X.iloc[te].reset_index(drop=True),'y':y.iloc[te].reset_index(drop=True),'groups':None if g is None else g.iloc[te].reset_index(drop=True)},out/'test.pkl')
    info={'dataset':key,'uci_id':SPECS[key]['id'],'source':SPECS[key]['source'],'positive_class':SPECS[key]['positive'],'source_rows':len(ds.data.original),'downloaded_rows_used_before_cleaning':len(raw),'clean_rows':len(X),'train_rows':len(tr),'test_rows':len(te),'features':list(X.columns),'group_split':g is not None,'phishing_cap':phishing_cap if key=='phishing' else None,'seed':SEED}
    (out/'dataset.json').write_text(json.dumps(info,indent=2))
    return info
