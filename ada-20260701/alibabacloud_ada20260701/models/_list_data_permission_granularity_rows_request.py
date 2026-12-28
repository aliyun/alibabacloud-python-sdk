# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDataPermissionGranularityRowsRequest(DaraModel):
    def __init__(
        self,
        customer_user_id: str = None,
        granularity_id: str = None,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # Optional. The business system user ID used to exactly filter authorization data.
        self.customer_user_id = customer_user_id
        # Required. The ID of the destination permission granularity.
        # 
        # This parameter is required.
        self.granularity_id = granularity_id
        # Optional. The keyword used to perform a fuzzy search by business system user ID, permission dimension value, or remark.
        self.keyword = keyword
        # The minimum value is 1, and the default value is 100. If the value exceeds 100, it is processed as 100. Explicitly passing 0 returns a parameter error.
        self.max_results = max_results
        # Do not pass this parameter for the first request. When paginating, pass the value returned from the previous page and keep the filter conditions consistent. An empty string indicates the last page.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.customer_user_id is not None:
            result['CustomerUserId'] = self.customer_user_id

        if self.granularity_id is not None:
            result['GranularityId'] = self.granularity_id

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomerUserId') is not None:
            self.customer_user_id = m.get('CustomerUserId')

        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

