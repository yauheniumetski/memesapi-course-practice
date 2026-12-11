import pytest
import os
from config.settings import BASE_URL, API_NAME
from clients.auth_client import AuthClient
from clients.meme_client import MemeClient
from utils.assertions import Assertions
from dotenv import load_dotenv, set_key
import allure
import random

ENV_FILE = '.env'


@pytest.fixture()
def auth_client(assertions) -> AuthClient:
    return AuthClient(BASE_URL, assertions)


@pytest.fixture()
def assertions() -> Assertions:
    return Assertions()


@pytest.fixture(scope="session")
def access_token(auth_client) -> str:
    load_dotenv(ENV_FILE, override=True)

    client = auth_client
    token = os.getenv('API_TOKEN')

    try:
        if not token or not client.verify_token(token):
            token = auth_client.login(API_NAME).json()['token']

            set_key(ENV_FILE, 'API_TOKEN', token)
        return token
    finally:
        client.close()


@pytest.fixture(scope="session")
def meme_client(access_token):
    client = MemeClient(
        base_url=BASE_URL,
        token=access_token,
    )
    yield client
    client.close()


@pytest.fixture()
@allure.step("Generate test value for string data type value")
def generate_test_string_value() -> str:
    return f"API_TEST_STR_{random.randint(1, 100)}"
