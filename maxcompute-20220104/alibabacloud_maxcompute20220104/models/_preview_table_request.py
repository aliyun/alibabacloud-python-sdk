# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PreviewTableRequest(DaraModel):
    def __init__(
        self,
        max_item: int = None,
        schema_name: str = None,
    ):
        # The maximum number of rows to return for the preview. Default value: 10. The value cannot exceed the upper limit configured on the server.
        self.max_item = max_item
        # The name of the target schema.
        self.schema_name = schema_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_item is not None:
            result['maxItem'] = self.max_item

        if self.schema_name is not None:
            result['schemaName'] = self.schema_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxItem') is not None:
            self.max_item = m.get('maxItem')

        if m.get('schemaName') is not None:
            self.schema_name = m.get('schemaName')

        return self

