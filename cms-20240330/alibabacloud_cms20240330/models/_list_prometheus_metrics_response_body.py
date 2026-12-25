# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListPrometheusMetricsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        prometheus_metrics: List[main_models.ListPrometheusMetricsResponseBodyPrometheusMetrics] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The maximum number of records returned.
        self.max_results = max_results
        # The list of metrics.
        self.prometheus_metrics = prometheus_metrics
        # The request ID.
        self.request_id = request_id
        # The total number of metrics.
        self.total_count = total_count

    def validate(self):
        if self.prometheus_metrics:
            for v1 in self.prometheus_metrics:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        result['prometheusMetrics'] = []
        if self.prometheus_metrics is not None:
            for k1 in self.prometheus_metrics:
                result['prometheusMetrics'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        self.prometheus_metrics = []
        if m.get('prometheusMetrics') is not None:
            for k1 in m.get('prometheusMetrics'):
                temp_model = main_models.ListPrometheusMetricsResponseBodyPrometheusMetrics()
                self.prometheus_metrics.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListPrometheusMetricsResponseBodyPrometheusMetrics(DaraModel):
    def __init__(
        self,
        count: str = None,
        fee_type: str = None,
        job: str = None,
        metric: str = None,
        percent: str = None,
    ):
        # The number of metrics.
        self.count = count
        # The billing type. Valid values: Basic, Custom.
        self.fee_type = fee_type
        # The job to which the metric belongs.
        self.job = job
        # The metric name.
        self.metric = metric
        # The percentage of the metric.
        self.percent = percent

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['count'] = self.count

        if self.fee_type is not None:
            result['feeType'] = self.fee_type

        if self.job is not None:
            result['job'] = self.job

        if self.metric is not None:
            result['metric'] = self.metric

        if self.percent is not None:
            result['percent'] = self.percent

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('count') is not None:
            self.count = m.get('count')

        if m.get('feeType') is not None:
            self.fee_type = m.get('feeType')

        if m.get('job') is not None:
            self.job = m.get('job')

        if m.get('metric') is not None:
            self.metric = m.get('metric')

        if m.get('percent') is not None:
            self.percent = m.get('percent')

        return self

