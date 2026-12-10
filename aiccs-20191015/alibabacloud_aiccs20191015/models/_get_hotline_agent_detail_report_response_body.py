# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_aiccs20191015 import models as main_models
from darabonba.model import DaraModel

class GetHotlineAgentDetailReportResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetHotlineAgentDetailReportResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: str = None,
    ):
        # The status code. A value of Success indicates that the request is successful.
        self.code = code
        # The query result data.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The description of the status code.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the API call is successful. Valid values:
        # - **true**: The call is successful.
        # - **false**: The call fails.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.GetHotlineAgentDetailReportResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetHotlineAgentDetailReportResponseBodyData(DaraModel):
    def __init__(
        self,
        columns: List[main_models.GetHotlineAgentDetailReportResponseBodyDataColumns] = None,
        page: int = None,
        page_size: int = None,
        rows: List[Dict[str, Any]] = None,
        total: int = None,
    ):
        # The descriptions of the returned columns.
        self.columns = columns
        # The current page number.
        self.page = page
        # The number of entries per page.
        self.page_size = page_size
        # The returned data results.
        self.rows = rows
        # The total number of records.
        self.total = total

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

        if self.page is not None:
            result['Page'] = self.page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.rows is not None:
            result['Rows'] = self.rows

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.columns = []
        if m.get('Columns') is not None:
            for k1 in m.get('Columns'):
                temp_model = main_models.GetHotlineAgentDetailReportResponseBodyDataColumns()
                self.columns.append(temp_model.from_map(k1))

        if m.get('Page') is not None:
            self.page = m.get('Page')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Rows') is not None:
            self.rows = m.get('Rows')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class GetHotlineAgentDetailReportResponseBodyDataColumns(DaraModel):
    def __init__(
        self,
        key: str = None,
        title: str = None,
    ):
        # The metric.
        self.key = key
        # The metric description.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

