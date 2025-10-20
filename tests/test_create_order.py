import pytest
import requests
from data.urls import CREATE_ORDER
import allure
from helpers.courier_generator import generate_random_string


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цвета")
    @pytest.mark.parametrize('color', [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_different_colors(self, color):
        payload = {
            "firstName": generate_random_string(),
            "lastName": generate_random_string(),
            "address": "ул. Пушкина, д.1",
            "metroStation": "4",
            "phone": "+79998887766",
            "rentTime": 3,
            "deliveryDate": "2025-10-17",
            "comment": "Привет, курьер!",
            "color": color
        }

        response = requests.post(CREATE_ORDER, json=payload)
        assert response.status_code == 201, f"Ожидали 201, получили {response.status_code}"
        assert "track" in response.json(), "В ответе нет поля track"
