# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class InvokeDesktopServiceRequest(DaraModel):
    def __init__(
        self,
        account_id: str = None,
        content_type: str = None,
        header_json: str = None,
        host: str = None,
        method: str = None,
        param_json: str = None,
        path: str = None,
        sandbox_id: str = None,
    ):
        # This parameter is required.
        self.account_id = account_id
        self.content_type = content_type
        self.header_json = header_json
        self.host = host
        self.method = method
        self.param_json = param_json
        self.path = path
        # This parameter is required.
        self.sandbox_id = sandbox_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_id is not None:
            result['accountId'] = self.account_id

        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.header_json is not None:
            result['headerJson'] = self.header_json

        if self.host is not None:
            result['host'] = self.host

        if self.method is not None:
            result['method'] = self.method

        if self.param_json is not None:
            result['paramJson'] = self.param_json

        if self.path is not None:
            result['path'] = self.path

        if self.sandbox_id is not None:
            result['sandboxId'] = self.sandbox_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accountId') is not None:
            self.account_id = m.get('accountId')

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('headerJson') is not None:
            self.header_json = m.get('headerJson')

        if m.get('host') is not None:
            self.host = m.get('host')

        if m.get('method') is not None:
            self.method = m.get('method')

        if m.get('paramJson') is not None:
            self.param_json = m.get('paramJson')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('sandboxId') is not None:
            self.sandbox_id = m.get('sandboxId')

        return self

