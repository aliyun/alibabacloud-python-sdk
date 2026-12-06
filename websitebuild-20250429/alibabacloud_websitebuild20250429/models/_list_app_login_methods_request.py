# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAppLoginMethodsRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # Required. The Wanxiaozhi business instance ID. The ID must be 1 to 128 characters in length and can contain letters, digits, underscores, periods, colons, and hyphens.
        # 
        # This parameter is required.
        self.biz_id = biz_id
        # The reserved pagination field. This operation returns all valid logon methods for the instance at once. Omit this parameter when you call this operation.
        self.max_results = max_results
        # The reserved pagination cursor field. This operation does not require pagination. Omit this parameter when you call this operation.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

