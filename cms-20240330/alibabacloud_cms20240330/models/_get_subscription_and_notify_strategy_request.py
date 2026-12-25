# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetSubscriptionAndNotifyStrategyRequest(DaraModel):
    def __init__(
        self,
        uuid: str = None,
        workspace: str = None,
    ):
        # The ID of the subscription and notification policy to be queried, which corresponds to the `uuid` field of the policy object.
        # 
        # This parameter is required.
        self.uuid = uuid
        # The identifier of the workspace where the policy resides.
        # 
        # This parameter is required.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.uuid is not None:
            result['uuid'] = self.uuid

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('uuid') is not None:
            self.uuid = m.get('uuid')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

