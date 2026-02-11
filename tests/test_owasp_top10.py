import copy
import pytest
from utils.field_extractor import extract_fields, inject_value
from utils.payloads import PAYLOADS

@pytest.mark.security
def test_owasp_injections(scan_data, client):

    requests_list, cfg = scan_data

    for req in requests_list:

        if not isinstance(req["body"], dict):
            continue

        fields = extract_fields(req["body"])

        for field_path, value in fields:
            if not isinstance(value, str):
                continue

            for attack, payload_list in PAYLOADS.items():
                for payload in payload_list:

                    mutated = copy.deepcopy(req["body"])
                    inject_value(mutated, field_path, payload)

                    r = client.send(
                        req["method"],
                        req["url"],
                        req["headers"],
                        mutated
                    )

                    assert r.status_code < 500, f"{attack} crash at {field_path}"
