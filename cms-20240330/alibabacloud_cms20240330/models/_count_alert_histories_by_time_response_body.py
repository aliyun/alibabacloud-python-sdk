# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class CountAlertHistoriesByTimeResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.CountAlertHistoriesByTimeResponseBodyData] = None,
        request_id: str = None,
    ):
        # The list of time series statistical data. Each element represents the data at a specific point in time.
        self.data = data
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.CountAlertHistoriesByTimeResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class CountAlertHistoriesByTimeResponseBodyData(DaraModel):
    def __init__(
        self,
        sub_group_field_value: str = None,
        ts: int = None,
        value: int = None,
    ):
        # The value of the sub-grouping query field. If the value is null, it represents the total count at this point in time.
        self.sub_group_field_value = sub_group_field_value
        # The timestamp corresponding to the statistical data point.
        self.ts = ts
        # The number of alert history records.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.sub_group_field_value is not None:
            result['subGroupFieldValue'] = self.sub_group_field_value

        if self.ts is not None:
            result['ts'] = self.ts

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('subGroupFieldValue') is not None:
            self.sub_group_field_value = m.get('subGroupFieldValue')

        if m.get('ts') is not None:
            self.ts = m.get('ts')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

