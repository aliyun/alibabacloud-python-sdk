# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAutoClusterUtilityByProjectRequest(DaraModel):
    def __init__(
        self,
        schema: str = None,
        since_created: bool = None,
        table: str = None,
    ):
        # The name of the schema to which the table belongs.
        self.schema = schema
        # Specifies the scope of benefit statistics. A value of false specifies that the daily benefits from the latest batch of data are retrieved. A value of true specifies that the cumulative benefits after auto-clustering is applied are calculated. Default value: false.
        self.since_created = since_created
        # The name of the MaxCompute table.
        self.table = table

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.schema is not None:
            result['schema'] = self.schema

        if self.since_created is not None:
            result['sinceCreated'] = self.since_created

        if self.table is not None:
            result['table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('sinceCreated') is not None:
            self.since_created = m.get('sinceCreated')

        if m.get('table') is not None:
            self.table = m.get('table')

        return self

