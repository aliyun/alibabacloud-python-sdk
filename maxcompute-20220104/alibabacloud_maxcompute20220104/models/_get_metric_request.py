# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetMetricRequest(DaraModel):
    def __init__(
        self,
        end_time: int = None,
        period: int = None,
        region: str = None,
        select_info: str = None,
        start_time: int = None,
        tenant_id: str = None,
    ):
        # This parameter is required.
        self.end_time = end_time
        self.period = period
        self.region = region
        # This parameter is required.
        self.select_info = select_info
        # This parameter is required.
        self.start_time = start_time
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.period is not None:
            result['period'] = self.period

        if self.region is not None:
            result['region'] = self.region

        if self.select_info is not None:
            result['selectInfo'] = self.select_info

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('period') is not None:
            self.period = m.get('period')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('selectInfo') is not None:
            self.select_info = m.get('selectInfo')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

