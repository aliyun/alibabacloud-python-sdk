# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class GetDashboardExecutionResultResponseBody(DaraModel):
    def __init__(
        self,
        columns: List[main_models.GetDashboardExecutionResultResponseBodyColumns] = None,
        next_token: str = None,
        request_id: str = None,
        rows: str = None,
        total_count: int = None,
    ):
        # The ordered array of column metadata for the result set, including `Name`, `Type`, and `Nullable`. The order matches the cell order in each row of `Rows`.
        self.columns = columns
        # The opaque pagination token for the next page. This parameter is empty or not returned when all rows have been read.
        self.next_token = next_token
        # The unique identity of the request, used for Tracing Analysis and troubleshooting.
        self.request_id = request_id
        # The serialized two-dimensional JSON array string of the result rows for the current page. Each cell is a string, number, Boolean, or `null`. `DECIMAL` values are uniformly output as strings.
        self.rows = rows
        # The total number of rows in the result set for this query.
        self.total_count = total_count

    def validate(self):
        if self.columns:
            for v1 in self.columns:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Columns'] = []
        if self.columns is not None:
            for k1 in self.columns:
                result['Columns'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.rows is not None:
            result['Rows'] = self.rows

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.columns = []
        if m.get('Columns') is not None:
            for k1 in m.get('Columns'):
                temp_model = main_models.GetDashboardExecutionResultResponseBodyColumns()
                self.columns.append(temp_model.from_map(k1))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Rows') is not None:
            self.rows = m.get('Rows')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class GetDashboardExecutionResultResponseBodyColumns(DaraModel):
    def __init__(
        self,
        name: str = None,
        nullable: bool = None,
        type: str = None,
    ):
        # The name of the query result column.
        self.name = name
        # Specifies whether the cells in this column can be `null`.
        self.nullable = nullable
        # The physical type of the column. Valid values: `STRING`, `INTEGER`, `DECIMAL`, `BOOLEAN`, `DATE`, and `DATETIME`.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.nullable is not None:
            result['Nullable'] = self.nullable

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Nullable') is not None:
            self.nullable = m.get('Nullable')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

