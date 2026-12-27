import allure
import pytest


@allure.feature("Authorization")
@allure.story("Authorization user")
@allure.title("Authorization with valid name")
def test_authorize_with_valid_name(auth_client, generate_test_string_value, assertions):
    auth_client.login(generate_test_string_value)
    assertions.assert_status_code_is_200()


@allure.feature("Authorization")
@allure.story("Verify user authorization")
@allure.title("Authorization with valid name")
def test_check_nonexistent_token(auth_client, generate_test_string_value, assertions):
    auth_client.verify_token(generate_test_string_value)
    assertions.assert_status_code_is_404()


@allure.feature("Authorization")
@allure.story("Authorization user")
@allure.title("Authorization with invalid name")
@pytest.mark.parametrize(
    'name',
    [[], 123],
    ids=["Array data type", "Int data type"]
)
def test_authorize_with_invalid_name(auth_client, name, assertions):
    auth_client.login(name)
    assertions.assert_status_code_is_400()


@allure.feature("Authorization")
@allure.story("Authorization user")
@allure.title("Authorization with valid short string name")
@pytest.mark.parametrize(
    'name',
    ["", " "],
    ids=["Empty name", "Empty spaces name"]
)
def test_authorize_with_valid_short_string_name(auth_client, name, assertions):
    auth_client.login(name)
    assertions.assert_status_code_is_200()
