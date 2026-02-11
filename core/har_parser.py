import json

class HarParser:

    def __init__(self, file):
        self.file = file

    def parse(self):
        data = json.load(open(self.file))
        requests = []

        for entry in data["log"]["entries"]:
            req = entry["request"]

            headers = {h["name"]: h["value"] for h in req["headers"]}

            body = None
            if "postData" in req and "text" in req["postData"]:
                try:
                    body = json.loads(req["postData"]["text"])
                except:
                    body = req["postData"]["text"]

            requests.append({
                "name": req["url"],
                "method": req["method"],
                "url": req["url"],
                "headers": headers,
                "body": body
            })

        return requests
