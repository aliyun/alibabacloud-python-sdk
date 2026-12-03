# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class GetTenantPasswordStrategyResponseBody(DaraModel):
    def __init__(
        self,
        alternative_chars: List[str] = None,
        password_length: str = None,
        request_id: str = None,
    ):
        # The list of alternative characters in the password policy.
        self.alternative_chars = alternative_chars
        # The password length required by the password policy.
        self.password_length = password_length
        # The unique ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alternative_chars is not None:
            result['AlternativeChars'] = self.alternative_chars

        if self.password_length is not None:
            result['PasswordLength'] = self.password_length

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlternativeChars') is not None:
            self.alternative_chars = m.get('AlternativeChars')

        if m.get('PasswordLength') is not None:
            self.password_length = m.get('PasswordLength')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

