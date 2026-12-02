import allure
import requests
from faker import Faker
from config import BASE_URL


fake = Faker()


@allure.title("Отменить выполнение задачи")
@allure.story("CRUD: Update")
@allure.severity(allure.severity_level.NORMAL)
def test_edit():
    with allure.step("Создать задачу"):
        body = {"title": fake.sentence(), "completed": False}
        response = requests.post(BASE_URL, json=body)
        task_id = response.json()["id"]
        task_title = response.json()["title"]

    with allure.step("Проверить статус-код 200"):
        assert response.status_code == 200

    with allure.step("Проверить id и заголовок задачи"):
        response = requests.get(f"{BASE_URL}{task_id}")
        assert response.json()["id"] == task_id
        assert response.json()["title"] == task_title

    with allure.step("Отметить задачу выполненной"):
        body = {"completed": True}
        response = requests.patch(f"{BASE_URL}{task_id}", json=body)

    with allure.step("Проверить статус-код 200"):
        assert response.status_code == 200

    with allure.step("Получить задачу и убедиться, что она выполнена"):
        response = requests.get(f"{BASE_URL}{task_id}")
        assert response.status_code == 200
        assert response.json()["completed"]

    with allure.step("Отметить задачу не выполненной"):
        body = {"completed": False}
        response = requests.patch(f"{BASE_URL}{task_id}", json=body)

    with allure.step("Проверить статус-код 200"):
        assert response.status_code == 200

    with allure.step("Получить задачу и убедиться, что она не выполнена"):
        response = requests.get(f"{BASE_URL}{task_id}")
        assert response.status_code == 200
        assert response.json()["completed"] is False
