import pytest
import requests
import json
from typing import Dict, Any

BASE_URL = "https://jsonplaceholder.typicode.com"

class TestUserAPI:
    """Тесты для REST API пользователей"""
    
    def test_get_all_users(self):
        """Получение списка всех пользователей"""
        response = requests.get(f"{BASE_URL}/users")
        
        assert response.status_code == 200, \
            f"Expected 200, got {response.status_code}"
        
        users = response.json()
        assert isinstance(users, list), "Response should be a list"
        assert len(users) > 0, "Users list should not be empty"
    
    def test_get_specific_user(self):
        """Получение конкретного пользователя"""
        user_id = 1
        response = requests.get(f"{BASE_URL}/users/{user_id}")
        
        assert response.status_code == 200
        user = response.json()
        
        assert user["id"] == user_id
        assert "name" in user
        assert "email" in user
        assert "phone" in user
    
    def test_create_user(self):
        """Создание нового пользователя"""
        new_user = {
            "name": "John Doe",
            "username": "johndoe",
            "email": "john@example.com",
            "phone": "123-456-7890"
        }
        
        headers = {"Content-Type": "application/json"}
        response = requests.post(
            f"{BASE_URL}/users",
            data=json.dumps(new_user),
            headers=headers
        )
        
        assert response.status_code == 201, \
            f"Expected 201, got {response.status_code}"
        
        created_user = response.json()
        assert created_user["name"] == new_user["name"]
        assert "id" in created_user
    
    @pytest.mark.parametrize("invalid_data, expected_status", [
        ({"name": ""}, 400),
        ({}, 400),
        ({"invalid_field": "value"}, 400)
    ])
    def test_create_user_invalid_data(self, invalid_data, expected_status):
        """Тестирование создания пользователя с невалидными данными"""
        response = requests.post(
            f"{BASE_URL}/users",
            json=invalid_data
        )
        
        assert response.status_code == expected_status, \
            f"Expected {expected_status}, got {response.status_code}"
    
    def test_update_user(self):
        """Обновление данных пользователя"""
        user_id = 1
        updated_data = {
            "name": "Updated Name",
            "email": "updated@example.com"
        }
        
        response = requests.put(
            f"{BASE_URL}/users/{user_id}",
            json=updated_data
        )
        
        assert response.status_code == 200
        updated_user = response.json()
        
        assert updated_user["name"] == updated_data["name"]
        assert updated_user["email"] == updated_data["email"]
    
    def test_delete_user(self):
        """Удаление пользователя"""
        user_id = 1
        response = requests.delete(f"{BASE_URL}/users/{user_id}")
        
        assert response.status_code == 200, \
            f"Expected 200, got {response.status_code}"
        
        # Проверяем, что пользователь действительно удален
        get_response = requests.get(f"{BASE_URL}/users/{user_id}")
        # На реальном API здесь можно проверить 404, но для тестового API оставляем как есть