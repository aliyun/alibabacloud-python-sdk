# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_bdrc20230808 import models as main_models
from darabonba.model import DaraModel

class ListAgentSessionsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListAgentSessionsResponseBodyData = None,
        request_id: str = None,
    ):
        # The response data.
        self.data = data
        # The unique identifier of the request.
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
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.ListAgentSessionsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListAgentSessionsResponseBodyData(DaraModel):
    def __init__(
        self,
        content: List[main_models.ListAgentSessionsResponseBodyDataContent] = None,
        max_results: int = None,
        next_token: str = None,
        total_count: int = None,
    ):
        # The response content.
        self.content = content
        # The maximum number of results requested.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token
        # The total number of sessions.
        self.total_count = total_count

    def validate(self):
        if self.content:
            for v1 in self.content:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Content'] = []
        if self.content is not None:
            for k1 in self.content:
                result['Content'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.content = []
        if m.get('Content') is not None:
            for k1 in m.get('Content'):
                temp_model = main_models.ListAgentSessionsResponseBodyDataContent()
                self.content.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListAgentSessionsResponseBodyDataContent(DaraModel):
    def __init__(
        self,
        archived_time: int = None,
        created_time: int = None,
        last_message_time: int = None,
        session_id: str = None,
        title: str = None,
    ):
        # The time when the session was archived, in epoch seconds. A value of 0 indicates that the session is not archived.
        self.archived_time = archived_time
        # The time when the session was created.
        self.created_time = created_time
        # The time when the last user message was sent, in epoch seconds.
        self.last_message_time = last_message_time
        # The session ID.
        self.session_id = session_id
        # The session title.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.archived_time is not None:
            result['ArchivedTime'] = self.archived_time

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.last_message_time is not None:
            result['LastMessageTime'] = self.last_message_time

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArchivedTime') is not None:
            self.archived_time = m.get('ArchivedTime')

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('LastMessageTime') is not None:
            self.last_message_time = m.get('LastMessageTime')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

