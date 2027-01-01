"""Small bounded local Docker HTTP smoke test; not a public load test."""
import argparse
import json
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from http.client import HTTPException


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--base-url', default='http://127.0.0.1:10000')
    p.add_argument('--out', type=Path, default=Path('runtime-http.json'))
    a = p.parse_args()
    u = urlsplit(a.base_url)
    if u.scheme != 'http' or u.hostname not in {'127.0.0.1', 'localhost', '::1'} or u.username or u.password or u.path not in {'', '/'} or u.query or u.fragment:
        p.error('Only a local HTTP test service is supported')
    base = a.base_url.rstrip('/')
    report = {'scope': 'local constrained Docker container; not load or penetration testing', 'checks': []}

    def call(path, payload=None, timeout=45):
        data = None if payload is None else json.dumps(payload).encode()
        req = Request(base + path, data=data, headers={'Content-Type': 'application/json'})
        start = time.monotonic()
        try:
            with urlopen(req, timeout=timeout) as r:
                status, body = r.status, json.loads(r.read())
        except HTTPError as e:
            status = e.code
            try: body = json.loads(e.read())
            except (ValueError, UnicodeError): body = None
        return status, body, round(time.monotonic()-start, 4)

    def check(name, result, predicate):
        status, body, elapsed = result
        ok = bool(predicate(status, body))
        report['checks'].append({'name': name, 'status': status, 'seconds': elapsed, 'passed': ok})
        print(name, status, 'PASS' if ok else 'FAIL', flush=True)

    try:
        deadline = time.monotonic() + 90
        attempt = 0
        last = 'no response'
        while time.monotonic() < deadline:
            attempt += 1
            try:
                r = call('/ready', timeout=min(5, max(0.1, deadline-time.monotonic())))
                if r[0] == 200 and r[1] == {'status':'ready','models':4}:
                    report['startup_attempts'] = attempt
                    print(f'Container ready after {attempt} attempt(s)', flush=True)
                    break
                last = f'HTTP {r[0]} (readiness not confirmed)'
            except (OSError, HTTPException, ValueError) as exc:
                last = f'{type(exc).__name__}: {exc}'
            report['startup_attempts'] = attempt
            report['last_startup_error'] = last
            print(f'Waiting for readiness (attempt {attempt}): {last}', flush=True)
            time.sleep(min(2, max(0, deadline-time.monotonic())))
        else:
            raise RuntimeError(f'Container never became ready: {last}')
        check('ready', r, lambda s,b:s==200 and b=={'status':'ready','models':4})
        check('health', call('/health'), lambda s,b:s==200 and b.get('status')=='ok')
        check('models', call('/models'), lambda s,b:s==200 and set(b)=={'phishing','shoppers','maintenance','credit'})
        payload={'url':'https://example.com'}
        def valid(s,b):
            return s==200 and b['model']=='phishing' and 0<=b['score']<=1 and 'educational' in b.get('notice','').lower()
        check('single URL (string only)',call('/phishing/predict-url',payload),valid)
        check('bad scheme rejected',call('/phishing/predict-url',{'url':'ftp://example.com'}),lambda s,b:s==422)
        check('empty batch rejected',call('/phishing/predict-url/batch',{'rows':[]}),lambda s,b:s==422)
        check('101-row batch rejected',call('/phishing/predict-url/batch',{'rows':[payload]*101}),lambda s,b:s==422)
        check('100-row batch',call('/phishing/predict-url/batch',{'rows':[payload]*100}),lambda s,b:s==200 and len(b['results'])==100)
        # One wave of four simultaneous requests; no retries or sustained load.
        with ThreadPoolExecutor(max_workers=4) as ex:
            result=list(ex.map(lambda _:call('/phishing/predict-url',payload), range(4)))
        for i,r in enumerate(result): check(f'parallel request {i+1}',r,valid)
        check('ready after concurrent requests',call('/ready'),lambda s,b:s==200 and b.get('models')==4)
    except Exception as exc:
        report['error']=f'{type(exc).__name__}: {exc}'
        print(report['error'], flush=True)
    finally:
        report['passed']=not report.get('error') and bool(report['checks']) and all(x['passed'] for x in report['checks'])
        a.out.parent.mkdir(parents=True,exist_ok=True)
        a.out.write_text(json.dumps(report,indent=2),encoding='utf-8')
    if not report['passed']: raise SystemExit(f'Local runtime check failed; inspect {a.out}')

if __name__=='__main__': main()
