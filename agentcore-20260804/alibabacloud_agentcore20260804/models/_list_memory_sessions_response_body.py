# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class ListMemorySessionsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        items: List[main_models.ListMemorySessionsResponseBodyItems] = None,
        max_results: int = None,
        message: str = None,
        next_token: str = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The code of the request processing result.
        self.code = code
        # The HTTP status code corresponding to the request processing result.
        self.http_status_code = http_status_code
        # A record on the current page.
        self.items = items
        # The maximum number of records to return per page. Default value: 100. Valid values: 1 to 100.
        self.max_results = max_results
        # The description of the request processing result.
        self.message = message
        # The token for the next page. If this parameter is not returned, no more results are available.
        self.next_token = next_token
        # The unique ID of the request. You can provide this value when troubleshooting call issues.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of records that meet the filter conditions. This field may be empty if statistics are not provided.
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.message is not None:
            result['message'] = self.message

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListMemorySessionsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListMemorySessionsResponseBodyItems(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        created_at: str = None,
        metadata: Dict[str, str] = None,
        session_id: str = None,
        team_id: str = None,
        title: str = None,
        user_id: str = None,
    ):
        # The agent ID defined by the caller. If specified, it cannot be empty and can be up to 128 UTF-8 bytes in length.
        self.agent_id = agent_id
        # The creation time in RFC 3339 format with time zone.
        self.created_at = created_at
        # The string key-value tags set by the caller. A maximum of 16 tags are supported. A key can be up to 64 Unicode characters in length, and a value can be up to 1,024 Unicode characters in length. Empty strings are allowed. Nested objects or arrays are not supported.
        self.metadata = metadata
        # The session ID defined by the caller. If specified, it cannot be empty and can be up to 128 UTF-8 bytes in length.
        self.session_id = session_id
        # The business team ID defined by the caller. If specified, it cannot be empty and can be up to 128 UTF-8 bytes in length.
        self.team_id = team_id
        # The title of the session.
        self.title = title
        # The business user ID defined by the caller. If specified, it cannot be empty and can be up to 128 UTF-8 bytes in length.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['agentId'] = self.agent_id

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.metadata is not None:
            result['metadata'] = self.metadata

        if self.session_id is not None:
            result['sessionId'] = self.session_id

        if self.team_id is not None:
            result['teamId'] = self.team_id

        if self.title is not None:
            result['title'] = self.title

        if self.user_id is not None:
            result['userId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('metadata') is not None:
            self.metadata = m.get('metadata')

        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')

        if m.get('teamId') is not None:
            self.team_id = m.get('teamId')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        return self

