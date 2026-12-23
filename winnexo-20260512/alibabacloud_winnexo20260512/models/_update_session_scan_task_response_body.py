# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateSessionScanTaskResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        definition_id: str = None,
        message: str = None,
        request_id: str = None,
        version: int = None,
    ):
        # The business status code. A value of 200 indicates success. A backend error code, such as ERR.* or InvalidParameter.*, indicates failure.
        self.code = code
        # The ID of the task definition, which is returned by the create or list task operation. The value is a positive integer in text format.
        self.definition_id = definition_id
        # The error description. This parameter is empty if the request is successful.
        self.message = message
        # The request tracking ID.
        self.request_id = request_id
        # The current version of the task. When updating, pass the version number returned by the most recent query.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.definition_id is not None:
            result['definitionId'] = self.definition_id

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('definitionId') is not None:
            self.definition_id = m.get('definitionId')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

