# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class FixSqlByMetaAgentRequest(DaraModel):
    def __init__(
        self,
        db_id: str = None,
        error: str = None,
        model: str = None,
        query: str = None,
        sql: str = None,
    ):
        # The database ID. You can call the [ListDatabases](https://help.aliyun.com/document_detail/141873.html) operation to obtain the database ID.
        # 
        # This parameter is required.
        self.db_id = db_id
        # The error message.
        self.error = error
        # The name of the selected model. Only Qwen series models are supported.
        self.model = model
        # The remarks.
        self.query = query
        # The SQL statement that contains errors.
        # 
        # This parameter is required.
        self.sql = sql

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.db_id is not None:
            result['DbId'] = self.db_id

        if self.error is not None:
            result['Error'] = self.error

        if self.model is not None:
            result['Model'] = self.model

        if self.query is not None:
            result['Query'] = self.query

        if self.sql is not None:
            result['Sql'] = self.sql

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DbId') is not None:
            self.db_id = m.get('DbId')

        if m.get('Error') is not None:
            self.error = m.get('Error')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        if m.get('Sql') is not None:
            self.sql = m.get('Sql')

        return self

