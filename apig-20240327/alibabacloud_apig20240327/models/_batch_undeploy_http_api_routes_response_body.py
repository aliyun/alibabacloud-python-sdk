# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class BatchUndeployHttpApiRoutesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.BatchUndeployHttpApiRoutesResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The request status code. A value of Ok indicates that the request is successful. For the processing result of each route, see data.results.
        self.code = code
        # The undeployment results and quantity statistics for the current batch of routes.
        self.data = data
        # The error message returned when the request fails. For the cause of failure of a single route, see the errorMessage of the corresponding result.
        self.message = message
        # The unique identifier of the request, which can be used to troubleshoot call issues.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.BatchUndeployHttpApiRoutesResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class BatchUndeployHttpApiRoutesResponseBodyData(DaraModel):
    def __init__(
        self,
        failed_count: int = None,
        results: Dict[str, main_models.DataResultsValue] = None,
        skipped_count: int = None,
        success_count: int = None,
    ):
        # The number of routes that fail to be undeployed. This parameter is returned only in synchronous mode and is omitted in asynchronous mode.
        self.failed_count = failed_count
        # The undeployment results returned by route ID. Each key corresponds to a target route.
        self.results = results
        # The number of routes whose status is Skipped. This parameter is returned in both synchronous and asynchronous modes. Skipped routes are counted separately.
        self.skipped_count = skipped_count
        # The number of routes that are successfully undeployed. This parameter is returned only in synchronous mode and is omitted in asynchronous mode.
        self.success_count = success_count

    def validate(self):
        if self.results:
            for v1 in self.results.values():
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.failed_count is not None:
            result['failedCount'] = self.failed_count

        result['results'] = {}
        if self.results is not None:
            for k1, v1 in self.results.items():
                result['results'][k1] = v1.to_map() if v1 else None

        if self.skipped_count is not None:
            result['skippedCount'] = self.skipped_count

        if self.success_count is not None:
            result['successCount'] = self.success_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('failedCount') is not None:
            self.failed_count = m.get('failedCount')

        self.results = {}
        if m.get('results') is not None:
            for k1, v1 in m.get('results').items():
                temp_model = main_models.DataResultsValue()
                self.results[k1] = temp_model.from_map(v1)

        if m.get('skippedCount') is not None:
            self.skipped_count = m.get('skippedCount')

        if m.get('successCount') is not None:
            self.success_count = m.get('successCount')

        return self

