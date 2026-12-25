# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateInventoryJobRequest(DaraModel):
    def __init__(
        self,
        param: str = None,
    ):
        # The JSON string of the inventory parameters.
        # 
        # | Parameter | Type | Required | Description |
        # |--------|------|------|------|
        # | `instanceIds` | `List<Integer>` | No | The list of instance IDs selected for the inventory. |
        # | `dbIds` | `List<Integer>` | No | The list of database IDs selected for the inventory. |
        # | `tableIds` | `Map<Integer, List<String>>` | No | The list of tables selected for the inventory. The key is the database ID, and the value is the list of table names in the database. |
        self.param = param

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.param is not None:
            result['Param'] = self.param

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Param') is not None:
            self.param = m.get('Param')

        return self

