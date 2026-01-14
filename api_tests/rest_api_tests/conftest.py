import pytest
import requests
import json

@pytest.fixture
def api_client():
    """Фикстура для работы с API"""
    class APIClient:
        def __init__(self, base_url):
            self.base_url = base_url
            self.session = requests.Session()
        
        def get(self, endpoint, **kwargs):
            return self.session.get(f"{self.base_url}{endpoint}", **kwargs)
        
        def post(self, endpoint, **kwargs):
            return self.session.post(f"{self.base_url}{endpoint}", **kwargs)
        
        def put(self, endpoint, **kwargs):
            return self.session.put(f"{self.base_url}{endpoint}", **kwargs)
        
        def delete(self, endpoint, **kwargs):
            return self.session.delete(f"{self.base_url}{endpoint}", **kwargs)
    
    return APIClient("https://jsonplaceholder.typicode.com")

@pytest.fixture
def test_user_data():
    """Тестовые данные пользователя"""
    return {
        "name": "Test User",
        "username": "testuser",
        "email": "test@example.com",
        "phone": "123-456-7890"
    }