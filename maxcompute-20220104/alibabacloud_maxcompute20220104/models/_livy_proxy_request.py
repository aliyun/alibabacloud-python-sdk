# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class LivyProxyRequest(DaraModel):
    def __init__(
        self,
        body: str = None,
        headers: Dict[str, str] = None,
        method: str = None,
        uri: str = None,
    ):
        # The request body to forward, encoded in Base64. Omit this parameter if there is no request body.
        self.body = body
        # The HTTP request headers to forward to the Livy server.
        self.headers = headers
        # The HTTP method to forward, such as GET, POST, or DELETE.
        self.method = method
        # The relative path to forward to the Livy server, which can include query parameters.
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body

        if self.headers is not None:
            result['headers'] = self.headers

        if self.method is not None:
            result['method'] = self.method

        if self.uri is not None:
            result['uri'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body = m.get('body')

        if m.get('headers') is not None:
            self.headers = m.get('headers')

        if m.get('method') is not None:
            self.method = m.get('method')

        if m.get('uri') is not None:
            self.uri = m.get('uri')

        return self

