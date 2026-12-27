import allure
import pytest


@allure.feature("Memes")
@allure.story("Update Memes")
@allure.title("Update meme by id with field: {field}")
@pytest.mark.parametrize(
    "field, value",
    [
        ("text", "value_text"),
        ("url", "value_url"),
        ("tags", ["value_tags"]),
        ("info", {"key": "value_info"}),
    ],
    ids=['update_field_text', "update_field_url", "update_field_tags", "update_field_info"]
)
def test_update_own_meme_with_valid_data(
        meme_client_authorized,
        assertions,
        field,
        value,
        create_base_meme_with_cleanup):
    payload = {field: value}
    meme_id, _ = create_base_meme_with_cleanup
    meme_client_authorized.update_meme(meme_id, **payload)
    assertions.assert_status_code_is_200()
    assertions.assert_response_contains_created_value_in_field(field, value)


@allure.feature("Memes")
@allure.story("Update Memes")
@allure.title("Update meme by id: unauthorized")
def test_update_unauthorized(
        meme_client,
        assertions,
        create_base_meme_with_cleanup):
    meme_id, _ = create_base_meme_with_cleanup
    meme_client.update_meme(meme_id)
    assertions.assert_status_code_is_401()


@allure.feature("Memes")
@allure.story("Update Memes")
@allure.title("Update meme by id of another user is forbidden")
@pytest.mark.parametrize(
    "meme_id",
    [1],
    ids=['another_users_meme_id']
)
def test_update_another_users_meme_forbidden(
        meme_client_authorized,
        assertions,
        meme_id):
    meme_client_authorized.update_meme(meme_id)
    assertions.assert_status_code_is_403()


@allure.feature("Memes")
@allure.story("Update Memes")
@allure.title("Update meme by id with field: {field}")
@pytest.mark.parametrize("field", ['text', "url", "tags", "info"])
@pytest.mark.parametrize(
    "invalid_value",
    [123, False],
    ids=["int_value", "bool_value"]
)
def test_update_meme_with_invalid_field_types(
        meme_client_authorized,
        assertions,
        field,
        invalid_value,
        create_base_meme_with_cleanup):
    payload = {field: invalid_value}
    meme_id, _ = create_base_meme_with_cleanup
    meme_client_authorized.update_meme(meme_id, **payload)
    assertions.assert_status_code_is_400()


@allure.feature("Memes")
@allure.story("Update Memes")
@allure.title("Update meme by id: nonexistent meme")
@pytest.mark.parametrize(
    "meme_id",
    [9999999999],
    ids=['nonexistent_meme_id']
)
def test_update_nonexistent_meme(
        meme_client_authorized,
        assertions,
        meme_id):
    meme_client_authorized.update_meme(meme_id)
    assertions.assert_status_code_is_404()
