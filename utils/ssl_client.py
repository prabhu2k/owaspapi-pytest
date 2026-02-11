import requests

class SSLClient:

    def __init__(self, cfg):
        ssl = cfg["ssl"]
        self.verify = ssl["ca_bundle"] if ssl["ca_bundle"] else ssl["verify"]
        self.cert = ssl["client_cert"]

    def send(self, method, url, headers, body):
        return requests.request(
            method,
            url,
            headers=headers,
            json=body,
            verify=self.verify,
            cert=self.cert,
            timeout=20
        )
