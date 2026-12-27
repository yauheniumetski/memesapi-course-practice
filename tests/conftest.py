import pytest
import os
from config.settings import BASE_URL, API_NAME
from clients.auth_client import AuthClient
from clients.meme_client import MemeClient
from utils.assertions import Assertions
from dotenv import load_dotenv, set_key
import allure
import random
import json

ENV_FILE = '.env'


@pytest.fixture()
def auth_client(assertions) -> AuthClient:
    return AuthClient(BASE_URL, assertions)


@pytest.fixture()
def assertions() -> Assertions:
    return Assertions()


@pytest.fixture()
def meme_client(assertions):
    client = MemeClient(
        base_url=BASE_URL,
        assertions=assertions,
        token=None
    )
    yield client
    client.close()


@pytest.fixture()
def access_token(auth_client) -> str:
    load_dotenv(ENV_FILE, override=True)

    client = auth_client
    token = os.getenv('API_TOKEN')

    try:
        if not token or not client.verify_token(token):
            token = auth_client.login(API_NAME).json()['token']

            set_key(ENV_FILE, 'API_TOKEN', token, quote_mode='never')
        return token
    finally:
        client.close()


@pytest.fixture()
def meme_client_authorized(access_token, assertions) -> MemeClient:
    client = MemeClient(
        base_url=BASE_URL,
        token=access_token,
        assertions=assertions
    )
    yield client
    client.close()


@pytest.fixture()
@allure.step("Generate test value for string data type value")
def generate_test_string_value() -> str:
    return f"API_TEST_STR_{random.randint(1, 100)}"


@pytest.fixture()
def create_base_meme_with_cleanup(create_base_meme, meme_client_authorized):
    meme_id, response_meme = create_base_meme

    yield meme_id, response_meme

    if meme_id:
        with allure.step(f"Delete base meme after test, id: {meme_id}"):
            meme_client_authorized.delete_meme(meme_id)


@pytest.fixture()
def create_base_meme(meme_client_authorized):
    with allure.step("Generate base meme for test"):
        response_meme = meme_client_authorized.create_meme()
        assert response_meme.status_code == 200, (
            f"Meme setup failed ({response_meme.status_code}): {response_meme.text}"
        )
        body = response_meme.json()
        meme_id = body.get('id')
        allure.attach(
            json.dumps(body, indent=2, ensure_ascii=False),
            name=f"Meme created, id: {meme_id}",
            attachment_type=allure.attachment_type.JSON,
        )

    return meme_id, response_meme
