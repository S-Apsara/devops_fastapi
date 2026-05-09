import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200

def test_add():
    response = client.get("/add?a=2&b=3")
    assert response.json()["result"] == 5

def test_subtract():
    response = client.get("/subtract?a=10&b=4")
    assert response.json()["result"] == 6

def test_multiply():
    response = client.get("/multiply?a=3&b=4")
    assert response.json()["result"] == 12

def test_divide():
    response = client.get("/divide?a=10&b=2")
    assert response.json()["result"] == 5

def test_divide_by_zero():
    response = client.get("/divide?a=5&b=0")
    assert response.status_code == 400
