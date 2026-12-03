# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListConversationsRequest(DaraModel):
    def __init__(
        self,
        agent_type: str = None,
        conversation_id: str = None,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
        status: str = None,
    ):
        # The agent type used to filter results. Valid values: MaxAgent (MaxCompute intelligent assistant, default value) and DataAgent (data analytics agent).
        self.agent_type = agent_type
        # The session ID used for exact match filtering. The maximum length is 128 characters.
        self.conversation_id = conversation_id
        # The keyword used to filter results by matching session titles. The maximum length is 100 characters.
        self.keyword = keyword
        # The maximum number of sessions to return in the current request. Valid values: 1 to 100. Default value: 20.
        self.max_results = max_results
        # The pagination token. Leave this parameter empty for the first query. For subsequent queries, pass the nextToken value returned in the previous response. An empty nextToken value in the response indicates that no more data is available.
        self.next_token = next_token
        # The session status used to filter results. Valid values: active (active sessions, default value) and archived (archived sessions).
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_type is not None:
            result['agentType'] = self.agent_type

        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentType') is not None:
            self.agent_type = m.get('agentType')

        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

