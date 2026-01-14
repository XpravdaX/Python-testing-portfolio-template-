from locust import HttpUser, task, between, TaskSet
import random

class UserBehavior(TaskSet):
    """Поведение пользователя при нагрузочном тестировании"""
    
    def on_start(self):
        """Действия при старте пользователя"""
        self.login()
    
    def login(self):
        """Вход в систему"""
        credentials = {
            "username": f"user{random.randint(1, 1000)}",
            "password": "test123"
        }
        with self.client.post("/api/login", json=credentials, catch_response=True) as response:
            if response.status_code == 200:
                self.token = response.json().get("token")
                response.success()
            else:
                response.failure(f"Login failed: {response.status_code}")
    
    @task(3)
    def get_user_profile(self):
        """Получение профиля пользователя (высокая частота)"""
        headers = {"Authorization": f"Bearer {self.token}"}
        with self.client.get("/api/profile", headers=headers, name="/api/profile") as response:
            if response.status_code != 200:
                response.failure(f"Failed to get profile: {response.status_code}")
    
    @task(2)
    def browse_products(self):
        """Просмотр товаров (средняя частота)"""
        with self.client.get("/api/products", name="/api/products") as response:
            if response.status_code != 200:
                response.failure(f"Failed to get products: {response.status_code}")
    
    @task(1)
    def create_order(self):
        """Создание заказа (низкая частота)"""
        order_data = {
            "product_id": random.randint(1, 100),
            "quantity": random.randint(1, 5)
        }
        headers = {"Authorization": f"Bearer {self.token}"}
        with self.client.post("/api/orders", json=order_data, headers=headers, name="/api/orders") as response:
            if response.status_code != 201:
                response.failure(f"Failed to create order: {response.status_code}")
    
    @task(1)
    def view_order_history(self):
        """Просмотр истории заказов"""
        headers = {"Authorization": f"Bearer {self.token}"}
        with self.client.get("/api/orders", headers=headers, name="/api/orders") as response:
            if response.status_code != 200:
                response.failure(f"Failed to get orders: {response.status_code}")

class WebsiteUser(HttpUser):
    """Класс пользователя для нагрузочного тестирования"""
    tasks = [UserBehavior]
    wait_time = between(1, 3)  # Ожидание между задачами 1-3 секунды
    
    def on_stop(self):
        """Действия при остановке пользователя"""
        pass