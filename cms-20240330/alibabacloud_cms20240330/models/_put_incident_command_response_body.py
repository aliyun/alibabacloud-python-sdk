# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any, List

from darabonba.model import DaraModel

class PutIncidentCommandResponseBody(DaraModel):
    def __init__(
        self,
        data: Any = None,
        data_list: List[Any] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_long: int = None,
    ):
        # The business return value of the command. The specific content varies depending on the command. When the `CLAIM` command is executed successfully, the value is a JSON string that contains the updated event information.
        self.data = data
        # The results returned on the current page for a list query command. When the `LIST_INCIDENTS` command is executed, this field contains the event records on the current page that match the query conditions.
        self.data_list = data_list
        # The maximum number of entries to return per page during paging in the current paged query. When the `LIST_INCIDENTS` command is executed, the default value is 20 if no positive integer is specified, and the maximum value is 100.
        self.max_results = max_results
        # The cursor used to continue paging in a paged query. For example, when the `LIST_INCIDENTS` command is executed, you can pass the cursor returned in the response to the `commandContent.nextToken` field of the same query to request subsequent results.
        self.next_token = next_token
        # Id of the request
        self.request_id = request_id
        # The total number of records that match the conditional criteria during paging in a paged query.
        self.total_long = total_long

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data

        if self.data_list is not None:
            result['dataList'] = self.data_list

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total_long is not None:
            result['totalLong'] = self.total_long

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            self.data = m.get('data')

        if m.get('dataList') is not None:
            self.data_list = m.get('dataList')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('totalLong') is not None:
            self.total_long = m.get('totalLong')

        return self

