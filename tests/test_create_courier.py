import requests
import allure
import pytest
from data.urls import CREATE_COURIER
from helpers.courier_generator import generate_random_string
from data.courier_data import SUCCESS_MESSAGE, SAME_LOGIN_MESSAGE, MISSING_FIELD_MESSAGE, DEFAULT_PASSWORD, DEFAULT_FIRST_NAME


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Курьера можно создать")
    def test_create_courier_success(self):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string(),
            "firstName": generate_random_string()
        }
        with allure.step("Отправляем POST-запрос на создание курьера"):
            response = requests.post(CREATE_COURIER, data=payload)
            allure.attach(str(payload), name="Payload", attachment_type=allure.attachment_type.JSON)

        with allure.step("Проверяем статус код ответа"):
            assert response.status_code == 201

        with allure.step("Проверяем, что ответ содержит ok=True"):
            assert response.json()["ok"] is True


    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_same_courier_twice(self):
        login = generate_random_string()
        payload = {

            "login": login,
            "password": DEFAULT_PASSWORD,
            "firstName": DEFAULT_FIRST_NAME
        }
        with allure.step("Создаем первого курьера"):
            first_response = requests.post(CREATE_COURIER, data=payload)
            allure.attach(str(payload), name="Первый payload", attachment_type=allure.attachment_type.JSON)
            assert first_response.status_code == 201

        with allure.step("Пробуем создать курьера с таким же логином"):
            second_response = requests.post(CREATE_COURIER, data=payload)
            allure.attach(str(payload), name="Второй payload", attachment_type=allure.attachment_type.JSON)

        with allure.step("Проверяем, что статус код 409 и сообщение об ошибке корректное"):
            assert second_response.status_code == 409
            assert second_response.json()["message"] == SAME_LOGIN_MESSAGE


    @allure.title("Нельзя создать курьера без обязательных полей")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_fields(self, missing_field):
        payload = {
            "login": generate_random_string(8),
            "password": generate_random_string(10),
            "firstName": generate_random_string(6)
        }
        payload.pop(missing_field)

        with allure.step(f"Отправляем POST-запрос с пропущенным полем: {missing_field}"):
            response = requests.post(CREATE_COURIER, data=payload)
            allure.attach(str(payload), name="Payload", attachment_type=allure.attachment_type.JSON)

        with allure.step("Проверяем, что статус код 400 и сообщение об ошибке корректное"):
            assert response.status_code == 400
            assert response.json()["message"] == MISSING_FIELD_MESSAGE












