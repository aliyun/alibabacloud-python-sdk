# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class OperateOdpsCatalogRequest(DaraModel):
    def __init__(
        self,
        body: str = None,
        headers: Dict[str, str] = None,
        method: str = None,
        path_name: str = None,
        search_params: Dict[str, str] = None,
    ):
        # The request body to forward to the catalog. If the target API operation accepts JSON, serialize the JSON object into a string. You can omit this parameter when querying the list of semantic models.
        self.body = body
        # The additional request headers to forward to the catalog. The key is the header name and the value is the corresponding string.
        self.headers = headers
        # The HTTP method to forward to the catalog. Specify GET, POST, PUT, DELETE, or PATCH based on the target API operation.
        # 
        # This parameter is required.
        self.method = method
        # The path of the target catalog API operation, which starts with /api/catalog/v1alpha/. Place query parameters in searchParams.
        # 
        # This parameter is required.
        self.path_name = path_name
        # The query parameters to forward to the catalog. The key is the parameter name and the value is passed as a string, such as setting pageSize to "20".
        self.search_params = search_params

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

        if self.path_name is not None:
            result['pathName'] = self.path_name

        if self.search_params is not None:
            result['searchParams'] = self.search_params

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body = m.get('body')

        if m.get('headers') is not None:
            self.headers = m.get('headers')

        if m.get('method') is not None:
            self.method = m.get('method')

        if m.get('pathName') is not None:
            self.path_name = m.get('pathName')

        if m.get('searchParams') is not None:
            self.search_params = m.get('searchParams')

        return self

