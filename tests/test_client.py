import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

from web_scraping_api import WebScrapingAPI


class ClientTest(unittest.TestCase):
    def setUp(self):
        test = self

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                test.sent = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                self.send_response(200)
                self.end_headers()
                self.wfile.write(json.dumps({'requestMetadata': {'status': 'ok'}}).encode())

            def log_message(self, *args):
                pass

        server = HTTPServer(('127.0.0.1', 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)

        self.client = WebScrapingAPI('key')
        self.client.api_url = f'http://127.0.0.1:{server.server_port}/'

    def test_params_are_sent_as_json_and_not_changed(self):
        params = {'url': 'https://example.com', 'outputFormat': ['markdown']}
        response = self.client.scrape(params)

        self.assertEqual(response.json()['requestMetadata']['status'], 'ok')
        self.assertEqual(self.sent, {'url': 'https://example.com', 'outputFormat': ['markdown'], 'source': 'python_sdk'})
        self.assertNotIn('source', params)

    def test_old_parameter_names_are_sent_under_the_new_ones(self):
        self.client.scrape({
            'url': 'https://example.com',
            'proxy_country': 'US',
            'js_scenario': [{'wait_for_and_click': '#more'}],
            'headers': {'x_custom': '1'},
        })

        self.assertEqual(self.sent, {
            'url': 'https://example.com',
            'proxyCountry': 'US',
            'jsScenario': [{'waitForAndClick': '#more'}],
            'headers': {'x_custom': '1'},
            'source': 'python_sdk',
        })



if __name__ == '__main__':
    unittest.main()
