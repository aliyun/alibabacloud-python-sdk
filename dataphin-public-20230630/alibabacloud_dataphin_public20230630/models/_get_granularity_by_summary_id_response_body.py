# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class GetGranularityBySummaryIdResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetGranularityBySummaryIdResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code of the request. A value of OK indicates that the request is normal.
        self.code = code
        # Data
        self.data = data
        # The HTTP status code returned by the backend.
        self.http_status_code = http_status_code
        # The error message of the request.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.GetGranularityBySummaryIdResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetGranularityBySummaryIdResponseBodyData(DaraModel):
    def __init__(
        self,
        dim_ids: List[int] = None,
        granularity_id: int = None,
        summary_id: int = None,
    ):
        # DimIds
        self.dim_ids = dim_ids
        # GranularityId
        self.granularity_id = granularity_id
        # SummaryId
        self.summary_id = summary_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dim_ids is not None:
            result['DimIds'] = self.dim_ids

        if self.granularity_id is not None:
            result['GranularityId'] = self.granularity_id

        if self.summary_id is not None:
            result['SummaryId'] = self.summary_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DimIds') is not None:
            self.dim_ids = m.get('DimIds')

        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('SummaryId') is not None:
            self.summary_id = m.get('SummaryId')

        return self

