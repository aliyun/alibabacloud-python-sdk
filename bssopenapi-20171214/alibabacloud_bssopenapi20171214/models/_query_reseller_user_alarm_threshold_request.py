# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryResellerUserAlarmThresholdRequest(DaraModel):
    def __init__(
        self,
        alarm_type: str = None,
        owner_id: int = None,
    ):
        # The alert type. This parameter is required. Valid values: quota_low_balance: low-balance alert for quotas.
        self.alarm_type = alarm_type
        self.owner_id = owner_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alarm_type is not None:
            result['AlarmType'] = self.alarm_type

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlarmType') is not None:
            self.alarm_type = m.get('AlarmType')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        return self

