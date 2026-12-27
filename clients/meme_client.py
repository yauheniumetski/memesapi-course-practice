
from clients.base_client import BaseClient
from requests import Response
import random
import allure


class MemeClient(BaseClient):
    def __init__(self, base_url: str, assertions, token: str | None = None):
        super().__init__(base_url, assertions, token)
        self.endpoint = 'meme'

    def _build_body(self,
                    text: str | None = None,
                    url: str | None = None,
                    tags: list[str] | None = None,
                    info: dict[str, str] | None = None
                    ) -> dict:
        if text is None:
            text = f'Default_text_{random.randint(0,1000)}'
        if url is None:
            url = f'Default_url_{random.randint(0,1000)}'
        if tags is None:
            tags = [f'Default_tag_{random.randint(0,1000)}']
        if info is None:
            info = {
                'info': f'Default_info_{random.randint(0,1000)}'
            }
        body: dict = {
            'text': text,
            'url': url,
            'tags': tags,
            'info': info
        }
        return body

    @allure.step("Get all memes")
    def get_memes(self) -> Response:
        response = self.get(
            self.endpoint,
        )
        return response

    @allure.step("Get meme by id")
    def get_meme(self, meme_id: int) -> Response:
        response = self.get(
            f'{self.endpoint}/{meme_id}'
        )
        return response

    @allure.step("Create meme")
    def create_meme(self, omit: list[str] = None, **kwargs) -> Response:
        omit = omit or []
        body: dict = self._build_body(**kwargs)
        for field in omit:
            body.pop(field, None)

        response = self.post(
            self.endpoint,
            json=body
        )
        return response

    @allure.step("Update meme by id")
    def update_meme(self, meme_id: int, **kwargs) -> Response:
        body: dict = self._build_body(**kwargs)
        body.update({'id': meme_id})
        response = self.put(
            f'{self.endpoint}/{meme_id}',
            json=body
        )
        return response

    @allure.step("Delete meme by id")
    def delete_meme(self, meme_id: int) -> Response:
        response = self.delete(
            f'{self.endpoint}/{meme_id}'
        )
        return response
