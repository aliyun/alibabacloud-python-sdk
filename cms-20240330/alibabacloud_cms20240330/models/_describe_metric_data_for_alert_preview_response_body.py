# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any, Dict

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class DescribeMetricDataForAlertPreviewResponseBody(DaraModel):
    def __init__(
        self,
        metric_list: List[main_models.DescribeMetricDataForAlertPreviewResponseBodyMetricList] = None,
        preview_result: Any = None,
        request_id: str = None,
        warnings: List[str] = None,
    ):
        # The list of metric data, where each element represents a time series.
        self.metric_list = metric_list
        # The response body of the preview action.
        self.preview_result = preview_result
        # The request ID.
        self.request_id = request_id
        # The list of warnings returned by the preview query.
        self.warnings = warnings

    def validate(self):
        if self.metric_list:
            for v1 in self.metric_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['metricList'] = []
        if self.metric_list is not None:
            for k1 in self.metric_list:
                result['metricList'].append(k1.to_map() if k1 else None)

        if self.preview_result is not None:
            result['previewResult'] = self.preview_result

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.warnings is not None:
            result['warnings'] = self.warnings

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.metric_list = []
        if m.get('metricList') is not None:
            for k1 in m.get('metricList'):
                temp_model = main_models.DescribeMetricDataForAlertPreviewResponseBodyMetricList()
                self.metric_list.append(temp_model.from_map(k1))

        if m.get('previewResult') is not None:
            self.preview_result = m.get('previewResult')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('warnings') is not None:
            self.warnings = m.get('warnings')

        return self

class DescribeMetricDataForAlertPreviewResponseBodyMetricList(DaraModel):
    def __init__(
        self,
        labels: Dict[str, Any] = None,
        points: List[main_models.DescribeMetricDataForAlertPreviewResponseBodyMetricListPoints] = None,
    ):
        # The set of labels.
        self.labels = labels
        # The list of data points.
        self.points = points

    def validate(self):
        if self.points:
            for v1 in self.points:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.labels is not None:
            result['labels'] = self.labels

        result['points'] = []
        if self.points is not None:
            for k1 in self.points:
                result['points'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('labels') is not None:
            self.labels = m.get('labels')

        self.points = []
        if m.get('points') is not None:
            for k1 in m.get('points'):
                temp_model = main_models.DescribeMetricDataForAlertPreviewResponseBodyMetricListPoints()
                self.points.append(temp_model.from_map(k1))

        return self

class DescribeMetricDataForAlertPreviewResponseBodyMetricListPoints(DaraModel):
    def __init__(
        self,
        t: str = None,
        v: str = None,
    ):
        # The timestamp of the data point in seconds, returned as a string.
        self.t = t
        # The value in string format.
        self.v = v

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.t is not None:
            result['t'] = self.t

        if self.v is not None:
            result['v'] = self.v

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('t') is not None:
            self.t = m.get('t')

        if m.get('v') is not None:
            self.v = m.get('v')

        return self

