# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetEcsQuotaUsageRequest(DaraModel):
    def __init__(
        self,
        agg_method: str = None,
        from_: int = None,
        region: str = None,
        sub_quota_nickname: str = None,
        tenant_id: str = None,
        to: int = None,
    ):
        # The metric aggregation method. Valid values: avg (average value, default) and max (maximum value).
        self.agg_method = agg_method
        # The start time of the query. The time is a UNIX timestamp in seconds.
        # 
        # This parameter is required.
        self.from_ = from_
        # The region ID. The server uses the region in the context of the current call.
        self.region = region
        # The name of the sub-quota. The current implementation aggregates data by tenant and region. This parameter is not used for filtering.
        self.sub_quota_nickname = sub_quota_nickname
        # The tenant ID. The server uses the tenant associated with the current call.
        self.tenant_id = tenant_id
        # The end time of the query. The time is a UNIX timestamp in seconds. The end time must be later than the start time, and the time range cannot exceed 7 days.
        # 
        # This parameter is required.
        self.to = to

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agg_method is not None:
            result['aggMethod'] = self.agg_method

        if self.from_ is not None:
            result['from'] = self.from_

        if self.region is not None:
            result['region'] = self.region

        if self.sub_quota_nickname is not None:
            result['subQuotaNickname'] = self.sub_quota_nickname

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.to is not None:
            result['to'] = self.to

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aggMethod') is not None:
            self.agg_method = m.get('aggMethod')

        if m.get('from') is not None:
            self.from_ = m.get('from')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('subQuotaNickname') is not None:
            self.sub_quota_nickname = m.get('subQuotaNickname')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('to') is not None:
            self.to = m.get('to')

        return self

