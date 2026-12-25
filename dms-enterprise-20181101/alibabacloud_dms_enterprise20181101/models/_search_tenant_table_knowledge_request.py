# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SearchTenantTableKnowledgeRequest(DaraModel):
    def __init__(
        self,
        db_id: str = None,
        limit: int = None,
        model: str = None,
        query: str = None,
        session_id: str = None,
    ):
        # The database ID. This parameter is optional. If you specify this parameter, the system searches for tables within the specified database. If you do not specify this parameter, the system searches for tables across databases at the tenant level.
        self.db_id = db_id
        # The maximum number of table knowledge entries to return. Default value: 20. Maximum value: 50.
        self.limit = limit
        # The name of the selected model. Only Qwen series models are supported.
        self.model = model
        # The description for searching tables by using natural language.
        # 
        # This parameter is required.
        self.query = query
        # The session ID. This parameter is optional.
        self.session_id = session_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.db_id is not None:
            result['DbId'] = self.db_id

        if self.limit is not None:
            result['Limit'] = self.limit

        if self.model is not None:
            result['Model'] = self.model

        if self.query is not None:
            result['Query'] = self.query

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DbId') is not None:
            self.db_id = m.get('DbId')

        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        return self

