# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sysom20231230 import models as main_models
from darabonba.model import DaraModel

class GetHotspotTrackingResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetHotspotTrackingResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The error code.
        self.code = code
        # The response data.
        self.data = data
        # The response message.
        self.message = message
        # The request ID.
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
            temp_model = main_models.GetHotspotTrackingResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetHotspotTrackingResponseBodyData(DaraModel):
    def __init__(
        self,
        cgroup: str = None,
        flame: main_models.GetHotspotTrackingResponseBodyDataFlame = None,
        pod_scope: str = None,
        series: main_models.GetHotspotTrackingResponseBodyDataSeries = None,
        table: str = None,
    ):
        # The name of the pod to query.
        self.cgroup = cgroup
        # The flame graph data.
        self.flame = flame
        # The pod scope for the query.
        self.pod_scope = pod_scope
        # The list of data.
        self.series = series
        # The name of the table to query.
        self.table = table

    def validate(self):
        if self.flame:
            self.flame.validate()
        if self.series:
            self.series.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cgroup is not None:
            result['cgroup'] = self.cgroup

        if self.flame is not None:
            result['flame'] = self.flame.to_map()

        if self.pod_scope is not None:
            result['podScope'] = self.pod_scope

        if self.series is not None:
            result['series'] = self.series.to_map()

        if self.table is not None:
            result['table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cgroup') is not None:
            self.cgroup = m.get('cgroup')

        if m.get('flame') is not None:
            temp_model = main_models.GetHotspotTrackingResponseBodyDataFlame()
            self.flame = temp_model.from_map(m.get('flame'))

        if m.get('podScope') is not None:
            self.pod_scope = m.get('podScope')

        if m.get('series') is not None:
            temp_model = main_models.GetHotspotTrackingResponseBodyDataSeries()
            self.series = temp_model.from_map(m.get('series'))

        if m.get('table') is not None:
            self.table = m.get('table')

        return self

class GetHotspotTrackingResponseBodyDataSeries(DaraModel):
    def __init__(
        self,
        columns: List[str] = None,
        values: List[List[str]] = None,
    ):
        # The list of column names.
        self.columns = columns
        # The list of hot spot time series data.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.columns is not None:
            result['columns'] = self.columns

        if self.values is not None:
            result['values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('columns') is not None:
            self.columns = m.get('columns')

        if m.get('values') is not None:
            self.values = m.get('values')

        return self

class GetHotspotTrackingResponseBodyDataFlame(DaraModel):
    def __init__(
        self,
        columns: List[str] = None,
        values: List[List[str]] = None,
    ):
        # The list of column names.
        self.columns = columns
        # The list of flame graph data.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.columns is not None:
            result['columns'] = self.columns

        if self.values is not None:
            result['values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('columns') is not None:
            self.columns = m.get('columns')

        if m.get('values') is not None:
            self.values = m.get('values')

        return self

