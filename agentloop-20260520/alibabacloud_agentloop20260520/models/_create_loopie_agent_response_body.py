# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateLoopieAgentResponseBody(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        description: str = None,
        name: str = None,
        request_id: str = None,
        updated_at: str = None,
        user_id: str = None,
    ):
        # The time when the agent was created. This field may be omitted in the creation response. You can call GetLoopieAgent to query it.
        self.created_at = created_at
        # The description submitted in the current request. After a repeated creation, you can call GetLoopieAgent to query the saved description.
        self.description = description
        # The business name of the Loopie assistant. This name is used when creating a session.
        self.name = name
        # The unique identifier of the request, which is used for troubleshooting.
        self.request_id = request_id
        # The time when the agent was last updated. This field may be omitted in the creation response. You can call GetLoopieAgent to query it.
        self.updated_at = updated_at
        # The ID of the Alibaba Cloud account to which the agent belongs.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.description is not None:
            result['description'] = self.description

        if self.name is not None:
            result['name'] = self.name

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.user_id is not None:
            result['userId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        return self

