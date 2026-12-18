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
        # 权益操作。QUERY 查询，UPGRADE 升级，DOWNGRADE 降级。
        # 
        # This parameter is required.
        self.action = action
        # 目标版本。升级和降级时必填。
        self.edition = edition
        # 幂等标识。升降级时必填。同一操作重试沿用原值，格式为 1 至 64 位字母、数字或 ._-。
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

