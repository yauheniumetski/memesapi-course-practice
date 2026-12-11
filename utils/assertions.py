import allure


class Assertions():
    def __init__(self):
        self.response = None

    def set_response(self, response):
        self.response = response

    @allure.step("Assert status code is 200")
    def assert_status_code_is_200(self) -> None:
        assert self.response.status_code == 200, (
            f"Expected status code 200, but got status code {self.response.status_code}"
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
