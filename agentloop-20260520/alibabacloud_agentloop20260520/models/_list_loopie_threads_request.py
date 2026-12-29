# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListLoopieThreadsRequest(DaraModel):
    def __init__(
        self,
        agentspace: str = None,
        include_mission: bool = None,
        max_results: int = None,
        next_token: str = None,
        object_id: str = None,
        object_type: str = None,
        status: str = None,
        thread_id: str = None,
    ):
        # Filters sessions by the name of the AgentSpace to which the sessions belong.
        self.agentspace = agentspace
        # A reserved parameter. Omit this parameter when querying global assistant sessions.
        self.include_mission = include_mission
        # The maximum number of records to return per page.
        self.max_results = max_results
        # The pagination token. Omit this parameter in the first query. For subsequent queries, pass the nextToken value from the previous response and keep the filter conditions unchanged.
        self.next_token = next_token
        # A reserved parameter. Omit this parameter when querying global assistant sessions.
        self.object_id = object_id
        # A reserved parameter. Omit this parameter when querying global assistant sessions.
        self.object_type = object_type
        # Filters sessions by status, such as active or archived. Sessions with completed conversations may have the archived status. Omit this parameter to query all historical sessions.
        self.status = status
        # Filters sessions by session ID.
        self.thread_id = thread_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agentspace is not None:
            result['agentspace'] = self.agentspace

        if self.include_mission is not None:
            result['includeMission'] = self.include_mission

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.object_id is not None:
            result['objectId'] = self.object_id

        if self.object_type is not None:
            result['objectType'] = self.object_type

        if self.status is not None:
            result['status'] = self.status

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentspace') is not None:
            self.agentspace = m.get('agentspace')

        if m.get('includeMission') is not None:
            self.include_mission = m.get('includeMission')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('objectId') is not None:
            self.object_id = m.get('objectId')

        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        return self

