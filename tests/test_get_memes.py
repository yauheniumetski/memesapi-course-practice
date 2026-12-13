import allure
import pytest


@allure.feature("Memes")
@allure.story("Get Memes")
@allure.title("Get all memes: created meme in the list")
def test_created_meme_appears_in_all_memes_list(meme_client_authorized, assertions, create_base_meme_with_cleanup):
    meme_id, _ = create_base_meme_with_cleanup
    meme_client_authorized.get_memes()
    assertions.assert_status_code_is_200()
    assertions.assert_response_contains_created_meme_id(meme_id)


@allure.feature("Memes")
@allure.story("Get Memes")
@allure.title("Get meme by id")
def test_get_single_meme_by_valid_id(meme_client_authorized, assertions, create_base_meme_with_cleanup):
    meme_id, _ = create_base_meme_with_cleanup
    meme_client_authorized.get_meme(meme_id)
    assertions.assert_status_code_is_200()
    assertions.assert_response_contains_created_meme_id(meme_id)


@allure.feature("Memes")
@allure.story("Get Memes")
@allure.title("Get meme by id: negative")
@pytest.mark.parametrize(
    "meme_id",
    [-1, 0, 'qwe'],
    ids=["negative id", "0 id", "string value"]
)
def test_get_single_meme_negative(meme_client_authorized, assertions, meme_id):
    meme_client_authorized.get_meme(meme_id)
    assertions.assert_status_code_is_404()
