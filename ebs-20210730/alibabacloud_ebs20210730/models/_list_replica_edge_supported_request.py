# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListReplicaEdgeSupportedRequest(DaraModel):
    def __init__(
        self,
        azone: str = None,
        max_results: int = None,
        next_token: str = None,
        region_id: str = None,
    ):
        # The zone ID.
        # 
        # This parameter is required.
        self.azone = azone
        # The maximum number of entries per page for a paged query. Valid values: 1 to 500. This parameter is not enabled.
        # 
        # Default value: 10.
        self.max_results = max_results
        # The query token. Set this parameter to the value of NextToken returned from the previous call. You do not need to specify this parameter for the first call. If you specify NextToken, the PageSize and PageNumber request parameters become invalid, and the TotalCount response parameter is invalid. This parameter is not enabled.
        self.next_token = next_token
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.azone is not None:
            result['Azone'] = self.azone

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Azone') is not None:
            self.azone = m.get('Azone')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

