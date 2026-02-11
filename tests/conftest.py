import pytest
from core.loader import load_requests
from utils.ssl_client import SSLClient

@pytest.fixture(scope="session")
def scan_data():
    return load_requests()

@pytest.fixture(scope="session")
def client(scan_data):
    _, cfg = scan_data
    return SSLClient(cfg)
