# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListPeriodicTaskJobsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListPeriodicTaskJobsResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        self.data = data
        self.error_code = error_code
        self.error_msg = error_msg
        self.http_code = http_code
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
            temp_model = main_models.ListPeriodicTaskJobsResponseBodyData()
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

class ListPeriodicTaskJobsResponseBodyData(DaraModel):
    def __init__(
        self,
        data_list: List[main_models.ListPeriodicTaskJobsResponseBodyDataDataList] = None,
        marker: str = None,
        max_item: int = None,
    ):
        self.data_list = data_list
        self.marker = marker
        self.max_item = max_item

    def validate(self):
        if self.data_list:
            for v1 in self.data_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['dataList'] = []
        if self.data_list is not None:
            for k1 in self.data_list:
                result['dataList'].append(k1.to_map() if k1 else None)

        if self.marker is not None:
            result['marker'] = self.marker

        if self.max_item is not None:
            result['maxItem'] = self.max_item

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data_list = []
        if m.get('dataList') is not None:
            for k1 in m.get('dataList'):
                temp_model = main_models.ListPeriodicTaskJobsResponseBodyDataDataList()
                self.data_list.append(temp_model.from_map(k1))

        if m.get('marker') is not None:
            self.marker = m.get('marker')

        if m.get('maxItem') is not None:
            self.max_item = m.get('maxItem')

        return self

class ListPeriodicTaskJobsResponseBodyDataDataList(DaraModel):
    def __init__(
        self,
        end_at_time: int = None,
        inst_id: str = None,
        status: str = None,
        submitted_at_time: int = None,
    ):
        self.end_at_time = end_at_time
        self.inst_id = inst_id
        self.status = status
        self.submitted_at_time = submitted_at_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_at_time is not None:
            result['endAtTime'] = self.end_at_time

        if self.inst_id is not None:
            result['instId'] = self.inst_id

        if self.status is not None:
            result['status'] = self.status

        if self.submitted_at_time is not None:
            result['submittedAtTime'] = self.submitted_at_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endAtTime') is not None:
            self.end_at_time = m.get('endAtTime')

        if m.get('instId') is not None:
            self.inst_id = m.get('instId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('submittedAtTime') is not None:
            self.submitted_at_time = m.get('submittedAtTime')

        return self

