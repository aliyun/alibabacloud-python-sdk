# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetAutoMvDetailResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetAutoMvDetailResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The latest details of the specified automatic materialized view.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the API request. Provide this identifier when troubleshooting call issues.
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
            temp_model = main_models.GetAutoMvDetailResponseBodyData()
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

class GetAutoMvDetailResponseBodyData(DaraModel):
    def __init__(
        self,
        create_time: int = None,
        date: str = None,
        name: str = None,
        owner: str = None,
        query: str = None,
        row_count: int = None,
        size: float = None,
        unit: str = None,
    ):
        # The time when the view was created, represented as a UNIX timestamp in seconds.
        self.create_time = create_time
        # The date of the detail statistics, in the yyyyMMdd format.
        self.date = date
        # The name of the automatic materialized view.
        self.name = name
        # The owner of the automatic materialized view.
        self.owner = owner
        # The query statement that defines the automatic materialized view.
        self.query = query
        # The number of rows recorded in the view.
        self.row_count = row_count
        # The amount of storage occupied by the view. For the unit, see unit.
        self.size = size
        # The unit of the storage occupied by the view.
        self.unit = unit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.date is not None:
            result['date'] = self.date

        if self.name is not None:
            result['name'] = self.name

        if self.owner is not None:
            result['owner'] = self.owner

        if self.query is not None:
            result['query'] = self.query

        if self.row_count is not None:
            result['rowCount'] = self.row_count

        if self.size is not None:
            result['size'] = self.size

        if self.unit is not None:
            result['unit'] = self.unit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('date') is not None:
            self.date = m.get('date')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('owner') is not None:
            self.owner = m.get('owner')

        if m.get('query') is not None:
            self.query = m.get('query')

        if m.get('rowCount') is not None:
            self.row_count = m.get('rowCount')

        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('unit') is not None:
            self.unit = m.get('unit')

        return self

