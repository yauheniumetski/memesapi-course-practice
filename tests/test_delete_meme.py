import allure
import pytest


@allure.feature("Memes")
@allure.story("Delete Meme")
@allure.title("Delete meme by id")
def test_delete_meme(meme_client_authorized, create_base_meme, assertions):
    meme_id, _ = create_base_meme
    meme_client_authorized.delete_meme(meme_id)
    assertions.assert_status_code_is_200()


@allure.feature("Memes")
@allure.story("Delete Meme")
@allure.title("Delete meme by id: unauthorized")
def test_delete_meme_unauthorized(meme_client, create_base_meme_with_cleanup, assertions):
    meme_id, _ = create_base_meme_with_cleanup
    meme_client.delete_meme(meme_id)
    assertions.assert_status_code_is_401()


@allure.feature("Memes")
@allure.story("Delete Meme")
@allure.title("Delete meme by id: second time")
def test_delete_already_deleted_meme(meme_client_authorized, create_base_meme, assertions):
    meme_id, _ = create_base_meme
    meme_client_authorized.delete_meme(meme_id)
    assertions.assert_status_code_is_200()
    meme_client_authorized.delete_meme(meme_id)
    assertions.assert_status_code_is_404()


@allure.feature("Memes")
@allure.story("Delete Meme")
@allure.title("Delete not own meme is forbidden")
@pytest.mark.parametrize(
    "not_own_meme_id",
    [1, 2],
    ids=["not_own_meme_id_1", "not_own_meme_id_2"]
)
def test_delete_another_users_meme_forbidden(
        meme_client_authorized,
        assertions,
        not_own_meme_id
):
    meme_client_authorized.delete_meme(not_own_meme_id)
    assertions.assert_status_code_is_403()


@allure.feature("Memes")
@allure.story("Delete Meme")
@allure.title("Delete not valid meme")
@pytest.mark.parametrize(
    "not_valid_meme_id",
    [-1, 0, "qwerty"],
    ids=["meme_id_negative", "meme_id_0", "meme_id_str"]
)
def test_delete_invalid_id_meme(
        meme_client_authorized,
        assertions,
        not_valid_meme_id
):
    meme_client_authorized.delete_meme(not_valid_meme_id)
    assertions.assert_status_code_is_404()
