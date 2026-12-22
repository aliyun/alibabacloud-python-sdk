# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_alidns20150109 import models as main_models
from darabonba.model import DaraModel

class DescribePdnsOperateLogsResponseBody(DaraModel):
    def __init__(
        self,
        logs: List[main_models.DescribePdnsOperateLogsResponseBodyLogs] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of operation logs for Public DNS.
        self.logs = logs
        # The page number of the returned result.
        self.page_number = page_number
        # The number of entries returned on each page.
        self.page_size = page_size
        # The ID of the request.
        self.request_id = request_id
        # The total number of entries that match the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.logs:
            for v1 in self.logs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Logs'] = []
        if self.logs is not None:
            for k1 in self.logs:
                result['Logs'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.logs = []
        if m.get('Logs') is not None:
            for k1 in m.get('Logs'):
                temp_model = main_models.DescribePdnsOperateLogsResponseBodyLogs()
                self.logs.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribePdnsOperateLogsResponseBodyLogs(DaraModel):
    def __init__(
        self,
        action: str = None,
        operate_time: str = None,
        type: str = None,
        content: str = None,
    ):
        # The operation action. For example, ADD indicates creation.
        self.action = action
        # The time when the operation occurred. The time is in UTC+8. Format: yyyy-MM-dd HH:mm:ss.
        self.operate_time = operate_time
        # The type of the business resource involved in the operation.
        self.type = type
        # The content of the operation log.
        self.content = content

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action

        if self.operate_time is not None:
            result['OperateTime'] = self.operate_time

        if self.type is not None:
            result['Type'] = self.type

        if self.content is not None:
            result['content'] = self.content

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            self.action = m.get('Action')

        if m.get('OperateTime') is not None:
            self.operate_time = m.get('OperateTime')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('content') is not None:
            self.content = m.get('content')

        return self

