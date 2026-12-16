# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class QueryAppDatabaseRecordsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.QueryAppDatabaseRecordsResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code returned when the request fails.
        self.code = code
        # The paging query results of site content records.
        self.data = data
        # The error message returned when the request fails.
        self.message = message
        # The unique identifier of the request. You can use this ID to troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the request was successful. For batch operations, also check the processing result of each record.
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
            temp_model = main_models.QueryAppDatabaseRecordsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class QueryAppDatabaseRecordsResponseBodyData(DaraModel):
    def __init__(
        self,
        has_more: bool = None,
        items: List[Dict[str, Any]] = None,
        next_cursor: Dict[str, str] = None,
        page: int = None,
        page_size: int = None,
        total: int = None,
    ):
        # Indicates whether a next page exists.
        self.has_more = has_more
        # The list of records on the current page. An empty list is returned if no records match the conditions.
        self.items = items
        # The cursor returned when a next page exists. It includes UpdatedAt and Id. Pass the entire object to the Cursor parameter in the next request.
        self.next_cursor = next_cursor
        # The current page number. This parameter is returned only for offset pagination.
        self.page = page
        # The number of records per page used in the current query.
        self.page_size = page_size
        # The total number of records that match the conditions. This parameter may not be returned if the total count is not requested.
        self.total = total

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.has_more is not None:
            result['HasMore'] = self.has_more

        if self.items is not None:
            result['Items'] = self.items

        if self.next_cursor is not None:
            result['NextCursor'] = self.next_cursor

        if self.page is not None:
            result['Page'] = self.page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HasMore') is not None:
            self.has_more = m.get('HasMore')

        if m.get('Items') is not None:
            self.items = m.get('Items')

        if m.get('NextCursor') is not None:
            self.next_cursor = m.get('NextCursor')

        if m.get('Page') is not None:
            self.page = m.get('Page')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

