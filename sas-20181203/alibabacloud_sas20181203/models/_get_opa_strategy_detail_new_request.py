# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetOpaStrategyDetailNewRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        strategy_id: int = None,
    ):
        self.resource_directory_account_id = resource_directory_account_id
        # The policy ID.
        # >You can call the [ListOpaClusterStrategyNew](https://help.aliyun.com/document_detail/2623574.html) operation to obtain the value of this parameter.
        # This parameter is required. If it is not provided, the API returns an HTTP 400 error with the error code -101.
        self.strategy_id = strategy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.strategy_id is not None:
            result['StrategyId'] = self.strategy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('StrategyId') is not None:
            self.strategy_id = m.get('StrategyId')

        return self

