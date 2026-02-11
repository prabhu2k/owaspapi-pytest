import json

class PostmanParser:

    def __init__(self, file):
        self.file = file

    def parse(self):
        data = json.load(open(self.file))
        requests = []

        for item in data["item"]:
            req = item["request"]

            method = req["method"]
            url = req["url"]["raw"]

            headers = {}
            for h in req.get("header", []):
                headers[h["key"]] = h["value"]

            body = None
            if "body" in req and "raw" in req["body"]:
                try:
                    body = json.loads(req["body"]["raw"])
                except:
                    body = req["body"]["raw"]

            requests.append({
                "name": item["name"],
                "method": method,
                "url": url,
                "headers": headers,
                "body": body
            })

        return requests
