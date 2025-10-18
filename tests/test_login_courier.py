import requests
import pytest
import allure
from data.urls import CREATE_COURIER, LOGIN_COURIER
from helpers.courier_generator import generate_random_string


@allure.feature("Авторизация курьера")
class TestLoginCourier:

    @pytest.fixture
    def courier(self):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string(),
            "firstName": generate_random_string()
        }
        requests.post(CREATE_COURIER, data=payload)
        return payload

    @allure.title("Курьер может авторизоваться")
    def test_courier_can_login(self, courier):
        response = requests.post(LOGIN_COURIER, data={
        "login": courier["login"],
        "password": courier["password"]
        })

        assert response.status_code == 200
        assert "id" in response.json()
    @allure.title("Ошибка, если указан неверный пароль")
    def test_login_with_wrong_password(self,courier):
        response = requests.post(LOGIN_COURIER, data={
            "login": courier["login"],
            "password": "wrong_pass"
        })
        assert  response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка, если указан неверный логин")
    def test_login_with_wrong_login(self, courier):
        response = requests.post(LOGIN_COURIER, data={
            "login": "unknown_login",
            "password": courier["password"]
        })
        assert  response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка, если отсутствует один из обязательных полей")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_missing_fields(self, courier, missing_field):
        payload = {
            "login": courier["login"],
            "password": courier["password"]
        }
        payload.pop(missing_field)
        response = requests.post(LOGIN_COURIER, data=payload)

        assert response.status_code == 404
        assert response.json()["message"] =="Недостаточно данных для входа"

    @allure.title("Ошибка если авторизация под несуществующим пользователем")
    def test_login_nonexistent_user(self):
        response = requests.post(LOGIN_COURIER, data={
            "login": generate_random_string(),
            "password": generate_random_string()
        })

        assert  response.status_code == 404
        assert response.json()["massage"] == "Учетная запись не найдена"

