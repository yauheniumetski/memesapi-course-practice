import requests
from utils.assertions import Assertions


class BaseClient:

    def __init__(self, base_url, assertions: Assertions | None = None, token=None):
        self.base_url: str = base_url
        self.session = requests.Session()
        self.response = None
        self.token: str = token
        self.assertions = assertions or Assertions()

    def _request(self, method: str, endpoint: str, **kwargs):
        url: str = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"

        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json",
        })

        if self.token:
            self.set_token(self.token)

        self.response = self.session.request(
            method=method,
            url=url,
            **kwargs
        )
        self.assertions.set_response(self.response)
        return self.response

    def set_token(self, token: str):
        self.session.headers["Authorization"] = token

    def get(self, endpoint: str, **kwargs):
        return self._request(method="GET", endpoint=endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs):
        return self._request(method="POST", endpoint=endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs):
        return self._request(method="PUT", endpoint=endpoint, **kwargs)

    def patch(self, endpoint: str, **kwargs):
        return self._request(method="PATCH", endpoint=endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs):
        return self._request(method="DELETE", endpoint=endpoint, **kwargs)

    def close(self):
        self.session.close()
