# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetProjectLogsRequest(DaraModel):
    def __init__(
        self,
        power_sql: bool = None,
        query: str = None,
    ):
        # Specifies whether to use Dedicated SQL. For more information, see [Enable Dedicated SQL](https://help.aliyun.com/document_detail/223777.html).
        # 
        # - true: Dedicated SQL is used.
        # - false (default): Standard SQL is used.
        # 
        # In addition to configuring Dedicated SQL by using the powerSql parameter settings, you can also use the **query** parameter.
        self.power_sql = power_sql
        # The standard SQL statement. For example, if the Logstore is named nginx-moni, you can query the number of visits between 2022-03-01 10:41:40 and 2022-03-01 10:56:40.
        # 
        # This parameter is required.
        self.query = query

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.power_sql is not None:
            result['powerSql'] = self.power_sql

        if self.query is not None:
            result['query'] = self.query

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('powerSql') is not None:
            self.power_sql = m.get('powerSql')

        if m.get('query') is not None:
            self.query = m.get('query')

        return self

