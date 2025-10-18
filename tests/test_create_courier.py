import requests
import allure
import pytest
from data.urls import CREATE_COURIER
from helpers.courier_generator import generate_random_string

@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Курьера можно создать")
    def test_create_courier_success(self):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string(),
            "firstName": generate_random_string()
        }
        response = requests.post(CREATE_COURIER, data=payload)

        assert response.status_code == 201
        assert response.json()["ok"] is True

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_same_courier_twice(self):
        login = generate_random_string()
        payload = {
            "login": login,
            "password": "1234",
            "firstName": "Leo"
        }
        requests.post(CREATE_COURIER,data=payload)
        response = requests.post(CREATE_COURIER, data=payload)
        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."


    @allure.title("Нельзя создать курьера без обязательных полей")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_fields(self, missing_field):
        payload = {
            "login": generate_random_string(8),
            "password": generate_random_string(10),
            "firstName": generate_random_string(6)
        }
        payload.pop(missing_field)
        response = requests.post(CREATE_COURIER, data=payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетный записи"












