# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListTablesRequest(DaraModel):
    def __init__(
        self,
        marker: str = None,
        max_item: int = None,
        prefix: str = None,
        schema_name: str = None,
        type: str = None,
    ):
        # Specifies the marker from which results are returned in alphabetical order.
        self.marker = marker
        # The maximum number of results to return per page.
        self.max_item = max_item
        # Specifies the prefix for the returned resource names. Only resources whose names start with the specified prefix are returned. For example, if the prefix is a, all returned resource names start with a.
        self.prefix = prefix
        # The schema name.
        self.schema_name = schema_name
        # The table type.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.marker is not None:
            result['marker'] = self.marker

        if self.max_item is not None:
            result['maxItem'] = self.max_item

        if self.prefix is not None:
            result['prefix'] = self.prefix

        if self.schema_name is not None:
            result['schemaName'] = self.schema_name

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('marker') is not None:
            self.marker = m.get('marker')

        if m.get('maxItem') is not None:
            self.max_item = m.get('maxItem')

        if m.get('prefix') is not None:
            self.prefix = m.get('prefix')

        if m.get('schemaName') is not None:
            self.schema_name = m.get('schemaName')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

