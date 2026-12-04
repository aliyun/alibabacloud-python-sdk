# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListPeriodicTasksResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListPeriodicTasksResponseBodyData = None,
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
            temp_model = main_models.ListPeriodicTasksResponseBodyData()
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

class ListPeriodicTasksResponseBodyData(DaraModel):
    def __init__(
        self,
        data_list: List[main_models.ListPeriodicTasksResponseBodyDataDataList] = None,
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
                temp_model = main_models.ListPeriodicTasksResponseBodyDataDataList()
                self.data_list.append(temp_model.from_map(k1))

        if m.get('marker') is not None:
            self.marker = m.get('marker')

        if m.get('maxItem') is not None:
            self.max_item = m.get('maxItem')

        return self

class ListPeriodicTasksResponseBodyDataDataList(DaraModel):
    def __init__(
        self,
        created_time: int = None,
        id: str = None,
        last_modified_time: int = None,
        name: str = None,
        owner: str = None,
        status: str = None,
    ):
        self.created_time = created_time
        self.id = id
        self.last_modified_time = last_modified_time
        self.name = name
        self.owner = owner
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_time is not None:
            result['createdTime'] = self.created_time

        if self.id is not None:
            result['id'] = self.id

        if self.last_modified_time is not None:
            result['lastModifiedTime'] = self.last_modified_time

        if self.name is not None:
            result['name'] = self.name

        if self.owner is not None:
            result['owner'] = self.owner

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createdTime') is not None:
            self.created_time = m.get('createdTime')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('lastModifiedTime') is not None:
            self.last_modified_time = m.get('lastModifiedTime')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('owner') is not None:
            self.owner = m.get('owner')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

