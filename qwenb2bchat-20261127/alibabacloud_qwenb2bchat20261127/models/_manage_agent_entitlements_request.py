# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ManageAgentEntitlementsRequest(DaraModel):
    def __init__(
        self,
        action: str = None,
        edition: str = None,
        operation_id: str = None,
    ):
        # The entitlement operation. Valid values: `QUERY` (query), `UPGRADE` (upgrade), and `DOWNGRADE` (downgrade).
        # 
        # This parameter is required.
        self.action = action
        # The target edition. Required for upgrades and downgrades.
        self.edition = edition
        # The idempotency key. Required for upgrades and downgrades. Retries for the same operation must reuse the original value. The value must be 1 to 64 characters in length and can contain letters, digits, periods (.), underscores (_), and hyphens (-).
        self.operation_id = operation_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['action'] = self.action

        if self.edition is not None:
            result['edition'] = self.edition

        if self.operation_id is not None:
            result['operationId'] = self.operation_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')

        if m.get('edition') is not None:
            self.edition = m.get('edition')

        if m.get('operationId') is not None:
            self.operation_id = m.get('operationId')

        return self

