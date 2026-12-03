# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAccessTokenResponseBody(DaraModel):
    def __init__(
        self,
        access_token_code: str = None,
        access_token_id: str = None,
        request_id: str = None,
    ):
        # The activation code. The code is returned only when you call this operation and cannot be queried later. Make sure that you properly save the code.
        self.access_token_code = access_token_code
        # The ID of the activation code.
        self.access_token_id = access_token_id
        # The request ID.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_token_code is not None:
            result['AccessTokenCode'] = self.access_token_code

        if self.access_token_id is not None:
            result['AccessTokenId'] = self.access_token_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessTokenCode') is not None:
            self.access_token_code = m.get('AccessTokenCode')

        if m.get('AccessTokenId') is not None:
            self.access_token_id = m.get('AccessTokenId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

