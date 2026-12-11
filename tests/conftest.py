import pytest
import os
from config.settings import BASE_URL, API_NAME
from clients.auth_client import AuthClient
from clients.meme_client import MemeClient
from dotenv import load_dotenv, set_key

ENV_FILE = '.env'


@pytest.fixture()
def auth_client():
    return AuthClient(BASE_URL)


@pytest.fixture(scope="session")
def access_token(auth_client):
    load_dotenv(ENV_FILE, override=True)

    client = auth_client
    token = os.getenv('API_TOKEN')

    try:
        if not token or not client.verify_token(token):
            token = auth_client.login(API_NAME)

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
