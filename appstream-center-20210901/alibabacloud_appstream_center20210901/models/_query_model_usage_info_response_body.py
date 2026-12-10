# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_appstream_center20210901 import models as main_models
from darabonba.model import DaraModel

class QueryModelUsageInfoResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.QueryModelUsageInfoResponseBodyData = None,
        request_id: str = None,
    ):
        # The model usage summary for the selected business, statistical window, and model type. If no statistical results are available for 24h or 1d queries without specified start and end dates, each metric returns 0. If no statistical results are available for other windows or custom date ranges, no valid metric values are provided. In this case, do not treat the usage as zero.
        self.data = data
        # The unique identifier of the request. It is used to locate and troubleshoot request issues.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.QueryModelUsageInfoResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class QueryModelUsageInfoResponseBodyData(DaraModel):
    def __init__(
        self,
        active_model_count: int = None,
        call_count: int = None,
        points_consumption: float = None,
    ):
        # The number of distinct models that have been called at least once within the query range. Unit: models. The value is deduplicated by model code. It may not be equal to TotalCount in the model usage list, because the latter may also include models that have not been called within the current query range.
        self.active_model_count = active_model_count
        # The total number of model calls within the query range, including both successful and failed calls. Unit: calls.
        self.call_count = call_count
        # The actual points consumed within the query range. Unit: points. The returned value can be displayed directly without further conversion.
        self.points_consumption = points_consumption

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.active_model_count is not None:
            result['ActiveModelCount'] = self.active_model_count

        if self.call_count is not None:
            result['CallCount'] = self.call_count

        if self.points_consumption is not None:
            result['PointsConsumption'] = self.points_consumption

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActiveModelCount') is not None:
            self.active_model_count = m.get('ActiveModelCount')

        if m.get('CallCount') is not None:
            self.call_count = m.get('CallCount')

        if m.get('PointsConsumption') is not None:
            self.points_consumption = m.get('PointsConsumption')

        return self

