# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateMaterializedViewRequest(DaraModel):
    def __init__(
        self,
        body: str = None,
        schema: str = None,
    ):
        # The JSON request body. name is the name of the new view, and id is the recommendation identifier. You can specify lifeCycle in days, refreshIntervalMin in minutes, or refreshCron as a cron expression.
        self.body = body
        # The name of the schema to which the materialized view belongs.
        self.schema = schema

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body

        if self.schema is not None:
            result['schema'] = self.schema

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body = m.get('body')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        return self

