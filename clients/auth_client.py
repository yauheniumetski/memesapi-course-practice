
from requests import HTTPError
from clients.base_client import BaseClient
import allure


class AuthClient(BaseClient):
    def __init__(self, base_url: str, token: str):
        super().__init__(base_url, token)
        self.endpoint = 'authorize'

    @allure.step("Login to meme with name")
    def login(self, name: str) -> str:

        response = self.post(
            self.endpoint,
            json={
                'name': name
            }
        )
        response.raise_for_status()
        return response.json()['token']

    @allure.step("Verify token is valid")
    def verify_token(self, token: str) -> bool | None | HTTPError:
        response = self.get(
            f'{self.endpoint}/{token}'
        )
        response.raise_for_status()
        return response.status_code == 200
