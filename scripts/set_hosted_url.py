"""Point the static Pages demo at the verified hosted Prediction Lab."""
from pathlib import Path
from urllib.parse import urlsplit
import json
import sys
if len(sys.argv) != 2:
    raise SystemExit("Usage: python scripts/set_hosted_url.py https://YOUR-SERVICE.onrender.com")
u = urlsplit(sys.argv[1].rstrip('/'))
if u.scheme != 'https' or not u.hostname or not u.hostname.endswith('.onrender.com') or u.netloc != u.hostname or u.path or u.query or u.fragment:
    raise SystemExit("Use the HTTPS service origin provided by Render, without a path")
path = Path(__file__).resolve().parents[1] / 'docs' / 'hosted-config.js'
path.write_text('window.DATAFORGE_HOSTED_ORIGIN = ' + json.dumps(u.geturl()) + ';\n', encoding='utf-8')
print('Configured:', u.geturl() + '/studio/predict.html')
