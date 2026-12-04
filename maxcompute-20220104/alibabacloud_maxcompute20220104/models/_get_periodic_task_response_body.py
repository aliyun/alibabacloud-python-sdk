# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetPeriodicTaskResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetPeriodicTaskResponseBodyData = None,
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
            temp_model = main_models.GetPeriodicTaskResponseBodyData()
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

class GetPeriodicTaskResponseBodyData(DaraModel):
    def __init__(
        self,
        condition: str = None,
        created_time: int = None,
        execute_cnt: int = None,
        id: str = None,
        last_execute_time: int = None,
        last_modified_time: int = None,
        name: str = None,
        owner: str = None,
        query: str = None,
        schedule_text: str = None,
        status: str = None,
    ):
        self.condition = condition
        self.created_time = created_time
        self.execute_cnt = execute_cnt
        self.id = id
        self.last_execute_time = last_execute_time
        self.last_modified_time = last_modified_time
        self.name = name
        self.owner = owner
        self.query = query
        self.schedule_text = schedule_text
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition is not None:
            result['condition'] = self.condition

        if self.created_time is not None:
            result['createdTime'] = self.created_time

        if self.execute_cnt is not None:
            result['executeCnt'] = self.execute_cnt

        if self.id is not None:
            result['id'] = self.id

        if self.last_execute_time is not None:
            result['lastExecuteTime'] = self.last_execute_time

        if self.last_modified_time is not None:
            result['lastModifiedTime'] = self.last_modified_time

        if self.name is not None:
            result['name'] = self.name

        if self.owner is not None:
            result['owner'] = self.owner

        if self.query is not None:
            result['query'] = self.query

        if self.schedule_text is not None:
            result['scheduleText'] = self.schedule_text

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('condition') is not None:
            self.condition = m.get('condition')

        if m.get('createdTime') is not None:
            self.created_time = m.get('createdTime')

        if m.get('executeCnt') is not None:
            self.execute_cnt = m.get('executeCnt')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('lastExecuteTime') is not None:
            self.last_execute_time = m.get('lastExecuteTime')

        if m.get('lastModifiedTime') is not None:
            self.last_modified_time = m.get('lastModifiedTime')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('owner') is not None:
            self.owner = m.get('owner')

        if m.get('query') is not None:
            self.query = m.get('query')

        if m.get('scheduleText') is not None:
            self.schedule_text = m.get('scheduleText')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

