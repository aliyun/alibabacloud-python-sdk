# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class PreviewTableResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.PreviewTableResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The table preview result, including the table name, column definitions, and data rows.
        self.data = data
        # The error code returned when the call fails.
        self.error_code = error_code
        # The error message returned when the call fails.
        self.error_msg = error_msg
        # The HTTP status code returned for an error response. An example is a parameter validation failure.
        self.http_code = http_code
        # The ID of the request. You can use this ID to query request logs and troubleshoot issues.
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
            temp_model = main_models.PreviewTableResponseBodyData()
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

class PreviewTableResponseBodyData(DaraModel):
    def __init__(
        self,
        name: str = None,
        rows: List[main_models.PreviewTableResponseBodyDataRows] = None,
        table_column_info: List[main_models.PreviewTableResponseBodyDataTableColumnInfo] = None,
    ):
        # The name of the target table.
        self.name = name
        # The data rows returned for this preview.
        self.rows = rows
        # The column definitions returned in the order they appear in the table.
        self.table_column_info = table_column_info

    def validate(self):
        if self.rows:
            for v1 in self.rows:
                 if v1:
                    v1.validate()
        if self.table_column_info:
            for v1 in self.table_column_info:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        result['rows'] = []
        if self.rows is not None:
            for k1 in self.rows:
                result['rows'].append(k1.to_map() if k1 else None)

        result['tableColumnInfo'] = []
        if self.table_column_info is not None:
            for k1 in self.table_column_info:
                result['tableColumnInfo'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        self.rows = []
        if m.get('rows') is not None:
            for k1 in m.get('rows'):
                temp_model = main_models.PreviewTableResponseBodyDataRows()
                self.rows.append(temp_model.from_map(k1))

        self.table_column_info = []
        if m.get('tableColumnInfo') is not None:
            for k1 in m.get('tableColumnInfo'):
                temp_model = main_models.PreviewTableResponseBodyDataTableColumnInfo()
                self.table_column_info.append(temp_model.from_map(k1))

        return self

class PreviewTableResponseBodyDataTableColumnInfo(DaraModel):
    def __init__(
        self,
        comment: str = None,
        label: str = None,
        name: str = None,
        type: str = None,
    ):
        # The comment of the column.
        self.comment = comment
        # The data security label of the column.
        self.label = label
        # The name of the column.
        self.name = name
        # The data type of the column.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['comment'] = self.comment

        if self.label is not None:
            result['label'] = self.label

        if self.name is not None:
            result['name'] = self.name

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('comment') is not None:
            self.comment = m.get('comment')

        if m.get('label') is not None:
            self.label = m.get('label')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class PreviewTableResponseBodyDataRows(DaraModel):
    def __init__(
        self,
        values: List[str] = None,
    ):
        # The values in the current row arranged in column order.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.values is not None:
            result['values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('values') is not None:
            self.values = m.get('values')

        return self

