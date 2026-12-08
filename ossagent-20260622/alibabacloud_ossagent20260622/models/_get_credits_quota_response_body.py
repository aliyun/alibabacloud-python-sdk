# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetCreditsQuotaResponseBody(DaraModel):
    def __init__(
        self,
        quota: int = None,
        request_id: str = None,
    ):
        # The monthly Credits usage quota configuration for the OSS Agent Alibaba Cloud account.
        self.quota = quota
        # Id of the request
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.quota is not None:
            result['quota'] = self.quota

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('quota') is not None:
            self.quota = m.get('quota')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

