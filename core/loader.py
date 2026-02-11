import yaml
from core.postman_parser import PostmanParser
from core.har_parser import HarParser

def load_requests():
    cfg = yaml.safe_load(open("config.yaml"))

    if cfg["input"]["type"] == "postman":
        parser = PostmanParser(cfg["input"]["file"])
    else:
        parser = HarParser(cfg["input"]["file"])

    return parser.parse(), cfg
