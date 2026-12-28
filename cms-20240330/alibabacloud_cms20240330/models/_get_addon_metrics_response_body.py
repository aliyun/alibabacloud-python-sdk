# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetAddonMetricsResponseBody(DaraModel):
    def __init__(
        self,
        groups: List[main_models.GetAddonMetricsResponseBodyGroups] = None,
        request_id: str = None,
    ):
        self.groups = groups
        self.request_id = request_id

    def validate(self):
        if self.groups:
            for v1 in self.groups:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['groups'] = []
        if self.groups is not None:
            for k1 in self.groups:
                result['groups'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.groups = []
        if m.get('groups') is not None:
            for k1 in m.get('groups'):
                temp_model = main_models.GetAddonMetricsResponseBodyGroups()
                self.groups.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetAddonMetricsResponseBodyGroups(DaraModel):
    def __init__(
        self,
        group: str = None,
        labels: List[main_models.GetAddonMetricsResponseBodyGroupsLabels] = None,
        metrics: List[main_models.GetAddonMetricsResponseBodyGroupsMetrics] = None,
    ):
        self.group = group
        self.labels = labels
        self.metrics = metrics

    def validate(self):
        if self.labels:
            for v1 in self.labels:
                 if v1:
                    v1.validate()
        if self.metrics:
            for v1 in self.metrics:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group is not None:
            result['group'] = self.group

        result['labels'] = []
        if self.labels is not None:
            for k1 in self.labels:
                result['labels'].append(k1.to_map() if k1 else None)

        result['metrics'] = []
        if self.metrics is not None:
            for k1 in self.metrics:
                result['metrics'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('group') is not None:
            self.group = m.get('group')

        self.labels = []
        if m.get('labels') is not None:
            for k1 in m.get('labels'):
                temp_model = main_models.GetAddonMetricsResponseBodyGroupsLabels()
                self.labels.append(temp_model.from_map(k1))

        self.metrics = []
        if m.get('metrics') is not None:
            for k1 in m.get('metrics'):
                temp_model = main_models.GetAddonMetricsResponseBodyGroupsMetrics()
                self.metrics.append(temp_model.from_map(k1))

        return self

class GetAddonMetricsResponseBodyGroupsMetrics(DaraModel):
    def __init__(
        self,
        description: str = None,
        labels: List[main_models.GetAddonMetricsResponseBodyGroupsMetricsLabels] = None,
        metric: str = None,
        type: str = None,
        unit: str = None,
    ):
        self.description = description
        self.labels = labels
        self.metric = metric
        self.type = type
        self.unit = unit

    def validate(self):
        if self.labels:
            for v1 in self.labels:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        result['labels'] = []
        if self.labels is not None:
            for k1 in self.labels:
                result['labels'].append(k1.to_map() if k1 else None)

        if self.metric is not None:
            result['metric'] = self.metric

        if self.type is not None:
            result['type'] = self.type

        if self.unit is not None:
            result['unit'] = self.unit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        self.labels = []
        if m.get('labels') is not None:
            for k1 in m.get('labels'):
                temp_model = main_models.GetAddonMetricsResponseBodyGroupsMetricsLabels()
                self.labels.append(temp_model.from_map(k1))

        if m.get('metric') is not None:
            self.metric = m.get('metric')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('unit') is not None:
            self.unit = m.get('unit')

        return self

class GetAddonMetricsResponseBodyGroupsMetricsLabels(DaraModel):
    def __init__(
        self,
        description: str = None,
        key: str = None,
        source: str = None,
    ):
        self.description = description
        self.key = key
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.key is not None:
            result['key'] = self.key

        if self.source is not None:
            result['source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('source') is not None:
            self.source = m.get('source')

        return self

class GetAddonMetricsResponseBodyGroupsLabels(DaraModel):
    def __init__(
        self,
        description: str = None,
        key: str = None,
        source: str = None,
    ):
        self.description = description
        self.key = key
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.key is not None:
            result['key'] = self.key

        if self.source is not None:
            result['source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('source') is not None:
            self.source = m.get('source')

        return self

