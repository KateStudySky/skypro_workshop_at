import allure
import pytest
import requests
from faker import Faker
from config import BASE_URL


fake = Faker()


@allure.title("Удаление задачи с несуществующим id")
@allure.story("CRUD: Delete")
@allure.severity(allure.severity_level.NORMAL)
@pytest.marl.xfail
def test_delete_non_exist_task():
    with allure.step("Создать задачу"):
        body = {"title": fake.sentence(), "completed": False}
        response = requests.post(BASE_URL, json=body)
        task_id = response.json()["id"]

    with allure.step("Создание несущетсвующего id"):
        nonexist_id = task_id + 999_999

    with allure.step("Удалить задачу"):
        response = requests.delete(f"{BASE_URL}{nonexist_id}")

    with allure.step("Проверить статус-код 400"):
        assert response.status_code == 400
