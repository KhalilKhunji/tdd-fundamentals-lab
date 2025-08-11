import pytest
from main import app
from fastapi.testclient import TestClient


client = TestClient(app)


def test_addition_route():
    response = client.get("/add?a=5&b=3")
    assert response.status_code == 200
    assert response.json() == {"result": 8}

def test_subtraction_route():
    response = client.get("/subtract?a=5&b=3")
    assert response.status_code == 200
    assert response.json() == {"result": 2}

def test_subtraction_negative_route():
    response = client.get("/subtract?a=5&b=10")
    assert response.status_code == 200
    assert response.json() == {"result": -5}

def test_multiplication_route():
    response = client.get("/multiply?a=5&b=3")
    assert response.status_code == 200
    assert response.json() == {"result": 15}

def test_multiplication_by_zero_route():
    response = client.get("/multiply?a=5&b=0")
    assert response.status_code == 200
    assert response.json() == {"result": 0}

def test_division_route():
    response = client.get("/divide?a=5&b=2")
    assert response.status_code == 200
    assert response.json() == {"result": 2.5}

def test_non_integer_error():
    response = client.get("/add?a=x&b=5")
    assert response.status_code == 422

    response = client.get("/subtract?a=x&b=5")
    assert response.status_code == 422

    response = client.get("/multiply?a=x&b=5")
    assert response.status_code == 422

    response = client.get("/divide?a=x&b=5")
    assert response.status_code == 422
