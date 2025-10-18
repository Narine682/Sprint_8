import pytest
import requests
import allure
from data.urls import CREATE_COURIER, LOGIN_COURIER
from helpers.courier_generator import generate_random_string

@pytest.fixture
@allure.step("Создание и удаления курьера перед тестом")
def courier():
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(6)
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    with allure.step("Отправляем запрос на создание курьера"):
        response = requests.post(CREATE_COURIER, data=payload)
        assert response.status_code in[201, 409], "Не удалось создать курьера"

    with allure.step("Авторизация курьера и получение ID"):
        login_response = requests.post(LOGIN_COURIER,data={
            "login": login,
            "password": password
            })
        courier_id = login_response.json().get("id")
        assert courier_id is not None,"ID курьера не найден"
    yield {
        "login": login,
        "password": password
        ,
        "id": courier_id
    }

    with allure.step("Удаление курьера после теста"):
        requests.delete(f"{CREATE_COURIER}/{courier_id}")
