import pytest
import allure
from helpers.courier_generator import generate_random_string
from helpers.couriers_api import create_courier, login_courier


@allure.feature("Авторизация курьера")
class TestLoginCourier:

    @allure.title("Курьер может авторизоваться")
    def test_courier_can_login(self, courier):
        with allure.step("Отправляем запрос нп авторизацию курьера"):
            response = login_courier({
                "login": courier["login"],
                "password": courier["password"]
            })

        with allure.step("Проверяем, что авторизация успешна"):
            assert response.status_code == 200
            assert "id" in response.json()
    @allure.title("Ошибка, если указан неверный пароль")
    def test_login_with_wrong_password(self,courier):
        with allure.step("Попробуем авторизоваться с неверным паролем"):
            response = login_courier({
                "login": courier["login"],
                "password": "wrong_pass"
            })
        with allure.step("Проверяем код и сообщение об ошибке"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка, если указан неверный логин")
    def test_login_with_wrong_login(self, courier):
        with allure.step("Пробуем авторизоваться с неверным логином"):
            response = login_courier({
                "login": "unknown_login",
                "password": courier["password"]
            })
        with allure.step("Проверяем код и сообщение об ошибке"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка, если отсутствует один из обязательных полей")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_missing_fields(self, courier, missing_field):
        payload = {
            "login": courier["login"],
            "password": courier["password"]
        }
        with allure.step(f"Удаляем обязательное поле: {missing_field}"):
            payload.pop(missing_field)
        with allure.step("Отправляем запрос без обязательного поля"):
            response = login_courier(payload)
        with allure.step("Проверяем ответ"):
            assert response.status_code == 404
            assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Ошибка если авторизация под несуществующим пользователем")
    def test_login_nonexistent_user(self):
        with allure.step("Проверяем ответ"):
            response = login_courier({
                "login": generate_random_string(),
                "password": generate_random_string()
            })
        with allure.step("Проверяем ответ"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"

