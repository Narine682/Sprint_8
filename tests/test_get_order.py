import requests
import allure
from data.urls import GET_ORDERS

@allure.feature("Получение списка заказов")
class TestGetOrders:
    @allure.title("Проверка, что возвращается список заказов")
    def test_get_orders_list(self):
        response = requests.get(GET_ORDERS)

        assert response.status_code == 200, "Неверный код ответа"
        assert "orders" in response.json(), "В ответе нет ключа 'orders'"
        assert isinstance(response.json()["orders"], list), "Поле 'orders' должно быть списком"
