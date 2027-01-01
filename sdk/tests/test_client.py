import io
import json
import unittest
from contextlib import redirect_stdout, redirect_stderr
from unittest.mock import patch
from urllib.error import HTTPError, URLError
from dataforge_ml_client import DataForgeClient, DataForgeError
from dataforge_ml_client.cli import main


class ClientTests(unittest.TestCase):
    def setUp(self):
        self.client = DataForgeClient('http://127.0.0.1:8000')

    def check_request(self, call, path, payload=None):
        with patch.object(self.client._opener, 'open', return_value=io.BytesIO(b'{"ok":true}')) as send:
            self.assertEqual(call(), {'ok': True})
            req = send.call_args.args[0]
            self.assertEqual(req.full_url, self.client.base_url + path)
            self.assertEqual(req.method, 'GET' if payload is None else 'POST')
            self.assertEqual(None if req.data is None else json.loads(req.data), payload)
            self.assertEqual(send.call_args.kwargs['timeout'], 90)

    def test_discovery(self):
        for method in ('health', 'ready', 'models'):
            self.check_request(getattr(self.client, method), '/' + method)
        self.check_request(lambda: self.client.schema('credit'), '/models/credit/schema')
        self.check_request(lambda: self.client.metrics('credit'), '/models/credit/metrics')

    def test_url(self):
        self.check_request(lambda: self.client.predict_url('https://example.com'), '/phishing/predict-url', {'url': 'https://example.com'})

    def test_urls(self):
        self.check_request(lambda: self.client.predict_urls(['https://example.com']), '/phishing/predict-url/batch', {'rows': [{'url': 'https://example.com'}]})

    def test_features(self):
        self.check_request(lambda: self.client.predict('maintenance', {'type': 'L'}), '/models/maintenance/predict', {'features': {'type': 'L'}})

    def test_batch(self):
        self.check_request(lambda: self.client.predict_batch('shoppers', [{'x': 1}]), '/models/shoppers/predict/batch', {'rows': [{'features': {'x': 1}}]})

    def test_validation(self):
        for call in (lambda: self.client.predict_urls([]), lambda: self.client.predict_urls(['x']*101), lambda: self.client.schema('../x'), lambda: self.client.predict_url(''), lambda: self.client.predict_url('x'*8193), lambda: self.client.predict('credit', {'x': float('nan')}), lambda: self.client.predict_urls(['x'*8192]*100), lambda: DataForgeClient('http://example.com'), lambda: DataForgeClient('https://a:b@example.com')):
            with self.assertRaises(ValueError):
                call()

    def test_http_error(self):
        with patch.object(self.client._opener, 'open', side_effect=HTTPError('http://localhost', 422, 'bad', {}, io.BytesIO(b'private'))):
            with self.assertRaises(DataForgeError) as ctx:
                self.client.ready()
            self.assertEqual(ctx.exception.status, 422)
            self.assertNotIn('private', str(ctx.exception))

    def test_network_error(self):
        with patch.object(self.client._opener, 'open', side_effect=URLError('offline')):
            with self.assertRaises(DataForgeError):
                self.client.health()

    def test_invalid_response(self):
        with patch.object(self.client._opener, 'open', return_value=io.BytesIO(b'not JSON')):
            with self.assertRaises(DataForgeError):
                self.client.health()

    def test_cli(self):
        with patch.object(DataForgeClient, 'models', return_value=['phishing']), redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(['models']), 0)
            self.assertEqual(json.loads(out.getvalue()), ['phishing'])
        with patch.object(DataForgeClient, 'health', side_effect=DataForgeError('offline')), redirect_stderr(io.StringIO()) as err:
            self.assertEqual(main(['health']), 1)
            self.assertIn('offline', err.getvalue())

    def test_timeout_malformed_and_oversized_responses(self):
        from dataforge_ml_client.client import MAX_RESPONSE
        with patch.object(self.client._opener, 'open', side_effect=TimeoutError('timed out')):
            with self.assertRaises(DataForgeError) as ctx:
                self.client.predict_url('https://secret.example/token=SUPER_SECRET_VALUE')
            self.assertIn('Could not reach the API', str(ctx.exception))
            self.assertNotIn('SUPER_SECRET_VALUE', str(ctx.exception))
        for raw in (b'{bad json', b'\xff\xfe', b' ' * (MAX_RESPONSE + 1)):
            with self.subTest(size=len(raw)):
                with patch.object(self.client._opener, 'open', return_value=io.BytesIO(raw)):
                    with self.assertRaises(DataForgeError) as ctx:
                        self.client.health()
                    if len(raw) > MAX_RESPONSE:
                        self.assertIn('size limit', str(ctx.exception))
                    else:
                        self.assertIn('valid JSON', str(ctx.exception))

    def test_non_success_http_statuses_hide_response_and_inputs(self):
        secret_body = b'{"detail":"leaked-api-key-XYZ999","url":"https://private.example"}'
        for status in (401, 429, 500, 503):
            with self.subTest(status=status):
                err = HTTPError('http://127.0.0.1:8000/phishing/predict-url', status, 'err', {}, io.BytesIO(secret_body))
                with patch.object(self.client._opener, 'open', side_effect=err):
                    with self.assertRaises(DataForgeError) as ctx:
                        self.client.predict_url('https://sensitive.example/?token=ABC123')
                    self.assertEqual(ctx.exception.status, status)
                    msg = str(ctx.exception)
                    self.assertIn(f'HTTP {status}', msg)
                    self.assertNotIn('XYZ999', msg)
                    self.assertNotIn('ABC123', msg)
                    self.assertNotIn('sensitive.example', msg)

    def test_cli_network_failures_exit_nonzero_without_leaking_inputs(self):
        cases = (
            TimeoutError('read timed out'),
            HTTPError('http://127.0.0.1:8000/phishing/predict-url', 503, 'down', {}, io.BytesIO(b'SECRET_BODY_42')),
            URLError('dns failed'),
        )
        for failure in cases:
            with self.subTest(failure=type(failure).__name__):
                stderr = io.StringIO()
                with patch('urllib.request.OpenerDirector.open', side_effect=failure), redirect_stderr(stderr):
                    code = main(['--base-url', 'http://127.0.0.1:8000', '--timeout', '1', 'url', 'https://victim.example/?key=MY_SECRET_KEY'])
                self.assertEqual(code, 1)
                output = stderr.getvalue()
                self.assertTrue(output.startswith('Error: '), output)
                self.assertNotIn('MY_SECRET_KEY', output)
                self.assertNotIn('SECRET_BODY_42', output)
                self.assertNotIn('victim.example', output)
        stderr = io.StringIO()
        with patch('urllib.request.OpenerDirector.open', return_value=io.BytesIO(b'not-json')), redirect_stderr(stderr):
            self.assertEqual(main(['--base-url', 'http://127.0.0.1:8000', 'health']), 1)
        self.assertIn('valid JSON', stderr.getvalue())

if __name__ == '__main__':
    unittest.main()
