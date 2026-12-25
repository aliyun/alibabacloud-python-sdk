# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeExpressSyncSharesRequest(DaraModel):
    def __init__(
        self,
        express_sync_ids: str = None,
        is_external: bool = None,
        security_token: str = None,
    ):
        # A list of express synchronization group IDs. The IDs are separated by commas.
        # 
        # This parameter is required.
        self.express_sync_ids = express_sync_ids
        # Specifies whether to query the shares that have been added to the express synchronization group. Valid values:
        # 
        # - true: queries the information about shares that can be added to the express synchronization group.
        # - false: queries the information about shares that are in the express synchronization group.
        # 
        # Default value: false.
        self.is_external = is_external
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.express_sync_ids is not None:
            result['ExpressSyncIds'] = self.express_sync_ids

        if self.is_external is not None:
            result['IsExternal'] = self.is_external

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpressSyncIds') is not None:
            self.express_sync_ids = m.get('ExpressSyncIds')

        if m.get('IsExternal') is not None:
            self.is_external = m.get('IsExternal')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

