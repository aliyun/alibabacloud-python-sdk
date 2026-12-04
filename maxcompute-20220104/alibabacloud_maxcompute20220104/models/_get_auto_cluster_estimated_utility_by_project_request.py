# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAutoClusterEstimatedUtilityByProjectRequest(DaraModel):
    def __init__(
        self,
        date: str = None,
        schema: str = None,
        table: str = None,
    ):
        # The date of the analysis batch, in the yyyyMMdd format. If this parameter is not specified, the latest batch of the corresponding dataset is used.
        self.date = date
        # The name of the schema to which the table belongs.
        self.schema = schema
        # The name of the MaxCompute table.
        self.table = table

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.date is not None:
            result['date'] = self.date

        if self.schema is not None:
            result['schema'] = self.schema

        if self.table is not None:
            result['table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('date') is not None:
            self.date = m.get('date')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('table') is not None:
            self.table = m.get('table')

        return self

