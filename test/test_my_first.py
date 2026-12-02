import allure


@allure.title("Простая проверка сложения")
@allure.story("Smoke")
@allure.severity(allure.severity_level.MINOR)
def test_addition():
    with allure.step("Сложить 1 и 1"):
        result = 1 + 1

    with allure.step("Проверить, что результат равен 2"):
        assert result == 2
