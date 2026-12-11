
from requests import HTTPError, Response
from clients.base_client import BaseClient
import allure


class AuthClient(BaseClient):
    def __init__(self, base_url: str, assertions):
        super().__init__(base_url)
        self.endpoint = 'authorize'
        self.assertions = assertions

    @allure.step("Login to meme with name")
    def login(self, name: str) -> Response:

        response = self.post(
            self.endpoint,
            json={
                'name': name
            }
        )
        self.assertions.set_response(response)
        return response

    @allure.step("Verify token is valid")
    def verify_token(self, token: str) -> bool | None | HTTPError:
        response = self.get(
            f'{self.endpoint}/{token}'
        )
        self.assertions.set_response(response)
        return response.status_code == 200
