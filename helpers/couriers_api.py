import requests
import allure
from data.urls import CREATE_COURIER, LOGIN_COURIER

def create_courier(payload):
    with allure.step("Создание курьера"):
        return requests.post(CREATE_COURIER, data=payload)

def login_courier(payload):
    with allure.step("Авторизация курьера"):
        return requests.post(LOGIN_COURIER, data=payload)