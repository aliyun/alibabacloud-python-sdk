# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class CreateAgentFileDownloadHeaders(DaraModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        idempotency_key: str = None,
    ):
        self.common_headers = common_headers
        # The idempotency key for the operation. When retrying a timed-out request, reuse the original key and parameters.
        # 
        # This parameter is required.
        self.idempotency_key = idempotency_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers

        if self.idempotency_key is not None:
            result['Idempotency-Key'] = self.idempotency_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')

        if m.get('Idempotency-Key') is not None:
            self.idempotency_key = m.get('Idempotency-Key')

        return self

