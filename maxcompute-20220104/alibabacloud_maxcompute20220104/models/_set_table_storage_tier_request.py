# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class SetTableStorageTierRequest(DaraModel):
    def __init__(
        self,
        body: List[main_models.SetTableStorageTierRequestBody] = None,
    ):
        # The list of tables or partitions for which to set the storage tiers.
        self.body = body

    def validate(self):
        if self.body:
            for v1 in self.body:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['body'] = []
        if self.body is not None:
            for k1 in self.body:
                result['body'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.body = []
        if m.get('body') is not None:
            for k1 in m.get('body'):
                temp_model = main_models.SetTableStorageTierRequestBody()
                self.body.append(temp_model.from_map(k1))

        return self

class SetTableStorageTierRequestBody(DaraModel):
    def __init__(
        self,
        partition_spec: str = None,
        schema_name: str = None,
        storage_tier: str = None,
        table_name: str = None,
    ):
        # The partition expression, in the format of ds=20240101/region=cn. If this parameter is not specified, the operation is performed at the table level.
        self.partition_spec = partition_spec
        # The name of the schema. If this parameter is not specified, the default schema is used.
        self.schema_name = schema_name
        # The target storage tier.
        self.storage_tier = storage_tier
        # The name of the table.
        self.table_name = table_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.partition_spec is not None:
            result['partitionSpec'] = self.partition_spec

        if self.schema_name is not None:
            result['schemaName'] = self.schema_name

        if self.storage_tier is not None:
            result['storageTier'] = self.storage_tier

        if self.table_name is not None:
            result['tableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('partitionSpec') is not None:
            self.partition_spec = m.get('partitionSpec')

        if m.get('schemaName') is not None:
            self.schema_name = m.get('schemaName')

        if m.get('storageTier') is not None:
            self.storage_tier = m.get('storageTier')

        if m.get('tableName') is not None:
            self.table_name = m.get('tableName')

        return self

