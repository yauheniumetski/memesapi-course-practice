import allure
import pytest


@allure.feature("Memes")
@allure.story("Create Memes")
@allure.title("Create meme with valid data")
def test_create_meme_with_valid_data(meme_client_authorized, assertions):
    payload = {
        "text": "text-1",
        "url": "https://example.com/meme.png",
        "tags": ["tag-1"],
        "info": {"key": "value"},
    }
    response = meme_client_authorized.create_meme(**payload)
    assertions.assert_status_code_is_200()

    body = response.json()
    assert body["id"]
    for field, value in payload.items():
        assertions.assert_response_contains_created_value_in_field(field, value)


@allure.feature("Memes")
@allure.story("Create Memes")
@allure.title("Create meme: unauthorized")
def test_create_meme_unauthorized(meme_client, assertions):
    meme_client.create_meme()
    assertions.assert_status_code_is_401()


@allure.feature("Memes")
@allure.story("Create Memes")
@allure.title("Create meme with missing required field")
@pytest.mark.parametrize(
    "omit_field",
    ["text", "url", "tags", "info"],
    ids=["omit_text", "omit_url", "omit_tags", "omit_info"]
)
def test_create_meme_missing_required_field(meme_client_authorized, assertions, omit_field):
    meme_client_authorized.create_meme(omit=[omit_field])
    assertions.assert_status_code_is_400()


@allure.feature("Memes")
@allure.story("Create Memes")
@allure.title("Create meme: invalid {field} = {invalid_value}")
@pytest.mark.parametrize("field", ['text', "url", "tags", "info"])
@pytest.mark.parametrize(
    "invalid_value",
    [123, False],
    ids=["int_value", "bool_value"]
)
def test_create_meme_with_invalid_field_types(meme_client_authorized, assertions, field, invalid_value):
    payload = {field: invalid_value}
    meme_client_authorized.create_meme(**payload)
    assertions.assert_status_code_is_400()


@allure.feature("Memes")
@allure.story("Create Memes")
@allure.title("Create meme: invalid text and url = {invalid_value}")
@pytest.mark.parametrize("field", ['text', "url"])
@pytest.mark.parametrize(
    "invalid_value",
    [(), {}, "A" * 5000000],
    ids=["list_value", "dict_value", "text_too_long"]
)
def test_create_meme_with_invalid_text_url_field_types(meme_client_authorized, assertions, field, invalid_value):
    payload = {field: invalid_value}
    meme_client_authorized.create_meme(**payload)
    assertions.assert_status_code_is_400()


@allure.feature("Memes")
@allure.story("Create Memes")
@allure.title("Create meme: invalid {field} = {invalid_value}")
@pytest.mark.parametrize("field", ['text', "url", "tags", "info"])
@pytest.mark.parametrize(
    "invalid_value",
    ["A" * 5000000],
    ids=["text_too_long"]
)
def test_create_meme_with_long_value_in_fields(meme_client_authorized, assertions, field, invalid_value):
    payload = {field: invalid_value}
    meme_client_authorized.create_meme(**payload)
    assertions.assert_status_code_is_413()
