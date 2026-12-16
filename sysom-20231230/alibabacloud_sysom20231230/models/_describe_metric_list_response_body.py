# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sysom20231230 import models as main_models
from darabonba.model import DaraModel

class DescribeMetricListResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: List[main_models.DescribeMetricListResponseBodyData] = None,
        message: str = None,
        request_id: str = None,
    ):
        # The status code.
        # - If `code == Success`, the authorization is successful.
        # - Other status codes indicate that the authorization failed. If the authorization fails, check the `message` field for the detailed error message.
        self.code = code
        # The response data.
        self.data = data
        # The error message.
        # - If the value of code is Success, this field is empty.
        # - Otherwise, this field contains the error message of the request.
        self.message = message
        # Id of the request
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
        if self.code is not None:
            result['code'] = self.code

        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.DescribeMetricListResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class DescribeMetricListResponseBodyData(DaraModel):
    def __init__(
        self,
        labels: str = None,
        metric_name: str = None,
        values: List[List[str]] = None,
    ):
        # The labels of the metric.
        self.labels = labels
        # The name of the metric.
        self.metric_name = metric_name
        # The metric data.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.labels is not None:
            result['labels'] = self.labels

        if self.metric_name is not None:
            result['metricName'] = self.metric_name

        if self.values is not None:
            result['values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('metricName') is not None:
            self.metric_name = m.get('metricName')

        if m.get('values') is not None:
            self.values = m.get('values')

        return self

