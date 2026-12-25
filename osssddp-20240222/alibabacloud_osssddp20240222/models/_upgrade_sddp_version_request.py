# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpgradeSddpVersionRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        oss_version: int = None,
    ):
        # The idempotency parameter. **[Deprecated]**
        self.client_token = client_token
        # The version number to upgrade to.
        self.oss_version = oss_version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.oss_version is not None:
            result['OssVersion'] = self.oss_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('OssVersion') is not None:
            self.oss_version = m.get('OssVersion')

        return self

