# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteExpressSyncRequest(DaraModel):
    def __init__(
        self,
        express_sync_id: str = None,
        security_token: str = None,
    ):
        # The ID of the express synchronization group.
        # 
        # This parameter is required.
        self.express_sync_id = express_sync_id
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.express_sync_id is not None:
            result['ExpressSyncId'] = self.express_sync_id

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpressSyncId') is not None:
            self.express_sync_id = m.get('ExpressSyncId')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

