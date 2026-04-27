import pytest
import requests

def test_get_all_products():
    url = 'https://automationexercise.com/api/productsList'
    response = requests.get(url)
    assert response.status_code == 200
    print("Response Body:", response.json())
    body = response.json()
    assert 'products' in body
    assert len(body['products']) > 0
