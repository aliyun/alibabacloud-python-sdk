# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetSpeedResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetSpeedResponseBodyData = None,
        request_id: str = None,
    ):
        # The migration speed statistics.
        self.data = data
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
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetSpeedResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetSpeedResponseBodyData(DaraModel):
    def __init__(
        self,
        detail: List[main_models.GetSpeedResponseBodyDataDetail] = None,
    ):
        # The list of statistics on the migration data volume for each data source.
        self.detail = detail

    def validate(self):
        if self.detail:
            for v1 in self.detail:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['detail'] = []
        if self.detail is not None:
            for k1 in self.detail:
                result['detail'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.detail = []
        if m.get('detail') is not None:
            for k1 in m.get('detail'):
                temp_model = main_models.GetSpeedResponseBodyDataDetail()
                self.detail.append(temp_model.from_map(k1))

        return self

class GetSpeedResponseBodyDataDetail(DaraModel):
    def __init__(
        self,
        source_id: int = None,
        source_name: str = None,
        value: List[main_models.GetSpeedResponseBodyDataDetailValue] = None,
    ):
        # The data source ID.
        self.source_id = source_id
        # The data source name.
        self.source_name = source_name
        # The list of migration data volumes aggregated by the specified granularity for the data source.
        self.value = value

    def validate(self):
        if self.value:
            for v1 in self.value:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.source_id is not None:
            result['sourceId'] = self.source_id

        if self.source_name is not None:
            result['sourceName'] = self.source_name

        result['value'] = []
        if self.value is not None:
            for k1 in self.value:
                result['value'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('sourceId') is not None:
            self.source_id = m.get('sourceId')

        if m.get('sourceName') is not None:
            self.source_name = m.get('sourceName')

        self.value = []
        if m.get('value') is not None:
            for k1 in m.get('value'):
                temp_model = main_models.GetSpeedResponseBodyDataDetailValue()
                self.value.append(temp_model.from_map(k1))

        return self

class GetSpeedResponseBodyDataDetailValue(DaraModel):
    def __init__(
        self,
        read_size: int = None,
        size: int = None,
        time: str = None,
    ):
        # The actual data volume read for completed migration tasks, in bytes.
        self.read_size = read_size
        # The planned data volume of completed migration tasks, in bytes.
        self.size = size
        # The statistical time. The format is yyyy-MM-dd when statistics are collected by day, and yyyy-MM-dd\"T\"HH when statistics are collected by hour.
        self.time = time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.read_size is not None:
            result['readSize'] = self.read_size

        if self.size is not None:
            result['size'] = self.size

        if self.time is not None:
            result['time'] = self.time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('readSize') is not None:
            self.read_size = m.get('readSize')

        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('time') is not None:
            self.time = m.get('time')

        return self

