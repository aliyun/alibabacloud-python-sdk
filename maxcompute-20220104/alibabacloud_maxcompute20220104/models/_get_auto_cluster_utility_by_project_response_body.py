# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetAutoClusterUtilityByProjectResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetAutoClusterUtilityByProjectResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The result of querying the actual benefits of auto-clustering for the project.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the API request. You can provide this identifier to troubleshoot API call issues.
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
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetAutoClusterUtilityByProjectResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetAutoClusterUtilityByProjectResponseBodyData(DaraModel):
    def __init__(
        self,
        benefit_job_count: int = None,
        cu_usage: float = None,
        date: str = None,
        saved_cu: float = None,
        saved_shuffle: float = None,
        saved_time: float = None,
    ):
        # The number of benefited jobs in the auto-clustering benefit statistics.
        self.benefit_job_count = benefit_job_count
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on this field. The example is provided only to illustrate the data type.
        self.cu_usage = cu_usage
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on this field. The example is provided only to illustrate the data type.
        self.date = date
        # The amount of computing resources saved by auto-clustering, in CU hours.
        self.saved_cu = saved_cu
        # The amount of shuffle data saved by auto-clustering, in GB.
        self.saved_shuffle = saved_shuffle
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on this field. The example is provided only to illustrate the data type.
        self.saved_time = saved_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.benefit_job_count is not None:
            result['benefitJobCount'] = self.benefit_job_count

        if self.cu_usage is not None:
            result['cuUsage'] = self.cu_usage

        if self.date is not None:
            result['date'] = self.date

        if self.saved_cu is not None:
            result['savedCu'] = self.saved_cu

        if self.saved_shuffle is not None:
            result['savedShuffle'] = self.saved_shuffle

        if self.saved_time is not None:
            result['savedTime'] = self.saved_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('benefitJobCount') is not None:
            self.benefit_job_count = m.get('benefitJobCount')

        if m.get('cuUsage') is not None:
            self.cu_usage = m.get('cuUsage')

        if m.get('date') is not None:
            self.date = m.get('date')

        if m.get('savedCu') is not None:
            self.saved_cu = m.get('savedCu')

        if m.get('savedShuffle') is not None:
            self.saved_shuffle = m.get('savedShuffle')

        if m.get('savedTime') is not None:
            self.saved_time = m.get('savedTime')

        return self

