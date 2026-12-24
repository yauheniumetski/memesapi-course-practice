import json

import allure
from requests import Response


class Assertions():
    def __init__(self):
        self.response: Response | None = None

    def set_response(self, response: Response | None) -> None:
        self.response = response

    @allure.step("Assert status code is 200")
    def assert_status_code_is_200(self) -> None:
        assert self.response.status_code == 200, (
            f"Expected status code 200, but got status code {self.response.status_code},"
            f" request body: {self.response.request.body}"
        )

    @allure.step("Assert status code is 404")
    def assert_status_code_is_404(self) -> None:
        assert self.response.status_code == 404, (
            f"Expected status code 404, but got status code {self.response.status_code}"
        )

    @allure.step("Assert status code is 400")
    def assert_status_code_is_400(self) -> None:
        assert self.response.status_code == 400, (
            f"Expected status code 400, but got status code {self.response.status_code}"
        )

    @allure.step("Assert status code is 413")
    def assert_status_code_is_413(self) -> None:
        assert self.response.status_code == 413, (
            f"Expected status code 413, but got status code {self.response.status_code}"
        )

    @allure.step("Assert status code is 403")
    def assert_status_code_is_403(self) -> None:
        assert self.response.status_code == 403, (
            f"Expected status code 403, but got status code {self.response.status_code}"
        )

    @allure.step("Assert response is not empty")
    def assert_response_not_empty(self) -> None:
        assert self.response.json(), (
            f"Expected not empty response, but got {self.response.json()}"
        )

    @allure.step("Assert response contains created meme id: {expected_id}")
    def assert_response_contains_created_meme_id(self, expected_id: int):
        response = self.response.json()

        if isinstance(response, dict) and "data" in response:
            memes = response["data"]
        else:
            memes = response
        normalized = [memes] if isinstance(memes, dict) else memes

        found = any(
            isinstance(meme, dict) and meme.get("id") == expected_id
            for meme in normalized
        )

        assert found, (
            f"Expected meme id {expected_id}, is not in response {json.dumps(response, indent=2)}"
        )

    @allure.step("Assert response contains created meme text: {expected_text}")
    def assert_response_contains_created_meme_text(self, expected_text: str):
        response = self.response.json()

        if isinstance(response, dict) and "data" in response:
            memes = response["data"]
        else:
            memes = response
        normalized = [memes] if isinstance(memes, dict) else memes

        found = any(
            isinstance(meme, dict) and meme.get("text") == expected_text
            for meme in normalized
        )

        assert found, (
            f"Expected meme text {expected_text}, is not in response {json.dumps(response, indent=2)}"
        )

    @allure.step("Assert response contains created meme field: {field} with value: {expected_value}")
    def assert_response_contains_created_value_in_field(self, field: str, expected_value: str):
        response = self.response.json()

        if isinstance(response, dict) and "data" in response:
            memes = response["data"]
        else:
            memes = response
        normalized = [memes] if isinstance(memes, dict) else memes

        found = any(
            isinstance(meme, dict) and meme.get(field) == expected_value
            for meme in normalized
        )

        assert found, (
            f"Expected meme value {expected_value} in field: {field}, "
            f"is not in response {json.dumps(response, indent=2)}"
        )
