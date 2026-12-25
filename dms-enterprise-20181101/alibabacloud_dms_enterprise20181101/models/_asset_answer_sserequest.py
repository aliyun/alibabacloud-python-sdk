# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AssetAnswerSSERequest(DaraModel):
    def __init__(
        self,
        db_id: str = None,
        model: str = None,
        query: str = None,
        query_id: str = None,
        session_id: str = None,
    ):
        # The database ID. This parameter is optional. If you specify this parameter, the Q&A is performed within the specified database. If you do not specify this parameter, tenant-level cross-database global Q&A is performed. You can call the [ListDatabases](https://help.aliyun.com/document_detail/141873.html) operation to obtain the database ID.
        self.db_id = db_id
        # The name of the selected model. Only Qwen series models are supported.
        self.model = model
        # The natural language question from the user.
        # 
        # This parameter is required.
        self.query = query
        # The request ID for the current Q&A round. This ID is used in the requestId field of SSE events.
        self.query_id = query_id
        # The session ID. This ID is used to associate the context of multi-turn conversations.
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

        if self.model is not None:
            result['Model'] = self.model

        if self.query is not None:
            result['Query'] = self.query

        if self.query_id is not None:
            result['QueryId'] = self.query_id

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DbId') is not None:
            self.db_id = m.get('DbId')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        if m.get('QueryId') is not None:
            self.query_id = m.get('QueryId')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        return self

